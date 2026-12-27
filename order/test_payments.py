"""Offline security regression for signed Stripe events and checkout attempts."""

import hashlib
import hmac
import json
import re
import time
from datetime import timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch
from uuid import uuid4

import stripe
from django.contrib import admin
from cart.cart import Cart
from product.models import Beverage
from django.contrib.auth.models import User
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Order, OrderItem


@override_settings(
    STRIPE_SECRET_KEY='sk_test_fake',
    STRIPE_WEBHOOK_SECRET='whsec_fictional',
    STRIPE_PAYMENT_MODE='test',
)
class StripePaymentHardeningTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='fictional_stripe_user')
        self.order = Order.objects.create(
            user=self.user, full_name='Fictional Customer',
            email='stripe@example.invalid', phone='0700000000',
            address='Fictional Address', payment_method=Order.PaymentMethod.CARD_ONLINE,
            stripe_checkout_session_id='cs_test_expected',
            stripe_checkout_attempt_id=uuid4(),
            stripe_checkout_attempt_started_at=timezone.now(),
            stripe_checkout_amount=1800, discount_amount=Decimal('2.00'),
        )
        OrderItem.objects.create(order=self.order, price=Decimal('10.00'), quantity=2)
        self.webhook = reverse('order:stripe_webhook')
        self.pay = reverse('order:pay', args=[self.order.pk])
        self.success = reverse('order:payment_success', args=[self.order.pk])
        self.csrf_client = Client(enforce_csrf_checks=True)

    def session(self, **changes):
        data = {
            'id': 'cs_test_expected', 'object': 'checkout.session',
            'status': 'complete', 'payment_status': 'paid', 'livemode': False,
            'mode': 'payment', 'currency': 'ron', 'amount_total': 1800,
            'metadata': {'order_id': str(self.order.pk),
                         'attempt_id': str(self.order.stripe_checkout_attempt_id)},
            'url': 'https://checkout.stripe.com/fictional',
        }
        data.update(changes)
        return data

    def send(self, session=None, *, event_type='checkout.session.completed',
             event_id='evt_fictional', live=False, signed=True, timestamp=None):
        event = {
            'id': event_id, 'object': 'event', 'type': event_type,
            'livemode': live, 'data': {'object': session if session is not None else self.session()},
        }
        raw = json.dumps(event, separators=(',', ':')).encode()
        return self.send_raw(raw, signed=signed, timestamp=timestamp)

    def send_raw(self, raw, *, signed=True, timestamp=None):
        stamp = int(time.time()) if timestamp is None else timestamp
        key = b'whsec_fictional' if signed else b'wrong_secret'
        digest = hmac.new(key, str(stamp).encode() + b'.' + raw, hashlib.sha256).hexdigest()
        return self.csrf_client.post(
            self.webhook, raw, content_type='application/json',
            HTTP_STRIPE_SIGNATURE=f't={stamp},v1={digest}',
        )

    def assert_paid(self, expected=True):
        self.order.refresh_from_db()
        self.assertIs(self.order.paid, expected)

    def test_signed_webhook_confirms_payment_without_browser(self):
        self.assertEqual(self.send().status_code, 200)
        self.assert_paid()

    def test_duplicate_events_are_idempotent(self):
        self.assertEqual(self.send().status_code, 200)
        self.assertEqual(self.send().status_code, 200)
        self.assertEqual(self.send(event_id='evt_other_fictional').status_code, 200)
        self.assert_paid()
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_expected')

    def test_invalid_signature_rejected(self):
        self.assertEqual(self.send(signed=False).status_code, 400)
        self.assert_paid(False)

    def test_stale_signature_rejected(self):
        self.assertEqual(self.send(timestamp=int(time.time()) - 3600).status_code, 400)
        self.assert_paid(False)

    def test_signed_invalid_json_rejected(self):
        self.assertEqual(self.send_raw(b'{bad-json').status_code, 400)
        self.assert_paid(False)

    @override_settings(STRIPE_WEBHOOK_SECRET='')
    def test_missing_webhook_secret_rejected(self):
        self.assertEqual(self.send().status_code, 503)
        self.assert_paid(False)

    def test_get_not_allowed(self):
        self.assertEqual(self.csrf_client.get(self.webhook).status_code, 405)
        self.assert_paid(False)

    def test_wrong_event_mode_rejected(self):
        self.assertEqual(self.send(live=True).status_code, 400)
        self.assert_paid(False)

    def test_wrong_session_rejected(self):
        self.assertEqual(self.send(self.session(id='cs_test_other')).status_code, 409)
        self.assert_paid(False)

    def test_wrong_attempt_rejected(self):
        metadata = {'order_id': str(self.order.pk), 'attempt_id': str(uuid4())}
        self.assertEqual(self.send(self.session(metadata=metadata)).status_code, 409)
        self.assert_paid(False)

    def test_wrong_amount_rejected(self):
        self.assertEqual(self.send(self.session(amount_total=1799)).status_code, 409)
        self.assert_paid(False)

    def test_wrong_currency_rejected(self):
        self.assertEqual(self.send(self.session(currency='eur')).status_code, 409)
        self.assert_paid(False)

    def test_wrong_session_mode_rejected(self):
        self.assertEqual(self.send(self.session(livemode=True)).status_code, 409)
        self.assert_paid(False)

    def test_unpaid_session_does_not_confirm(self):
        self.assertEqual(self.send(self.session(payment_status='unpaid')).status_code, 200)
        self.assert_paid(False)

    def test_failed_or_unrelated_events_do_not_confirm(self):
        self.assertEqual(self.send(event_type='checkout.session.async_payment_failed').status_code, 200)
        self.assertEqual(self.send(event_type='payment_intent.succeeded').status_code, 200)
        self.assert_paid(False)

    def test_legacy_unbound_session_rejected(self):
        Order.objects.filter(pk=self.order.pk).update(
            stripe_checkout_session_id='', stripe_checkout_attempt_id=None,
            stripe_checkout_amount=None,
        )
        self.assertEqual(self.send().status_code, 409)
        self.assert_paid(False)

    def test_signed_event_can_bind_exact_unbound_attempt(self):
        Order.objects.filter(pk=self.order.pk).update(stripe_checkout_session_id='')
        self.assertEqual(self.send().status_code, 200)
        self.assert_paid()
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_expected')

    def test_async_payment_succeeded(self):
        self.assertEqual(self.send(event_type='checkout.session.async_payment_succeeded').status_code, 200)
        self.assert_paid()

    def test_order_amount_changed_after_reservation_rejected(self):
        OrderItem.objects.filter(order=self.order).update(quantity=3)
        self.assertEqual(self.send().status_code, 409)
        self.assert_paid(False)

    def test_cash_order_cannot_be_confirmed_by_webhook(self):
        Order.objects.filter(pk=self.order.pk).update(payment_method=Order.PaymentMethod.NUMERAR)
        self.assertEqual(self.send().status_code, 409)
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_browser_wrong_session_never_retrieves(self, retrieve):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.success, {'session_id': 'cs_test_other'}).status_code, 302)
        retrieve.assert_not_called()
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_browser_wrong_amount_does_not_confirm(self, retrieve):
        self.client.force_login(self.user)
        retrieve.return_value = self.session(amount_total=1799)
        self.assertEqual(self.client.get(self.success, {'session_id': 'cs_test_expected'}).status_code, 302)
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_existing_open_session_reused_without_creation(self, retrieve, create):
        self.client.force_login(self.user)
        retrieve.return_value = self.session(status='open', payment_status='unpaid')
        response = self.client.post(self.pay)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, 'https://checkout.stripe.com/fictional')
        create.assert_not_called()
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_expired_session_creates_new_reserved_attempt(self, retrieve, create):
        self.client.force_login(self.user)
        retrieve.return_value = self.session(status='expired', payment_status='unpaid')
        original_attempt = self.order.stripe_checkout_attempt_id
        create.side_effect = lambda **kwargs: self.session(
            id='cs_test_new', status='open', payment_status='unpaid', metadata=kwargs['metadata']
        )
        response = self.client.post(self.pay)
        self.assertEqual(response.status_code, 302)
        self.order.refresh_from_db()
        self.assertNotEqual(self.order.stripe_checkout_attempt_id, original_attempt)
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_new')
        self.assertEqual(create.call_args.kwargs['line_items'][0]['price_data']['unit_amount'], 1800)
        self.assertEqual(create.call_args.kwargs['idempotency_key'],
                         f'pizzashop-checkout-{self.order.stripe_checkout_attempt_id}')

    @patch('order.views.stripe.checkout.Session.create')
    def test_failed_create_retries_same_idempotency_key(self, create):
        self.client.force_login(self.user)
        Order.objects.filter(pk=self.order.pk).update(stripe_checkout_session_id='')
        create.side_effect = [stripe.StripeError('fictional failure'), self.session(status='open', payment_status='unpaid')]
        self.assertEqual(self.client.post(self.pay).status_code, 503)
        first = create.call_args.kwargs['idempotency_key']
        self.assertEqual(self.client.post(self.pay).status_code, 302)
        self.assertEqual(create.call_args.kwargs['idempotency_key'], first)
        self.order.refresh_from_db()
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_expected')

    @patch('order.views.stripe.checkout.Session.create')
    def test_old_unbound_attempt_requires_reconciliation(self, create):
        self.client.force_login(self.user)
        Order.objects.filter(pk=self.order.pk).update(
            stripe_checkout_session_id='',
            stripe_checkout_attempt_started_at=timezone.now() - timedelta(hours=25),
        )
        self.assertEqual(self.client.post(self.pay).status_code, 503)
        create.assert_not_called()

    @patch('order.views.stripe.checkout.Session.create')
    def test_non_online_order_never_creates_session(self, create):
        self.client.force_login(self.user)
        Order.objects.filter(pk=self.order.pk).update(payment_method=Order.PaymentMethod.NUMERAR)
        self.assertEqual(self.client.post(self.pay).status_code, 302)
        create.assert_not_called()

    @patch('order.views.stripe.checkout.Session.create')
    def test_zero_total_never_creates_session(self, create):
        self.client.force_login(self.user)
        OrderItem.objects.filter(order=self.order).delete()
        Order.objects.filter(pk=self.order.pk).update(
            stripe_checkout_session_id='', stripe_checkout_attempt_id=None,
            stripe_checkout_amount=None,
        )
        self.assertEqual(self.client.post(self.pay).status_code, 503)
        create.assert_not_called()

    def test_online_paid_field_readonly_in_admin(self):
        model_admin = admin.site._registry[Order]
        self.assertIn('paid', model_admin.get_readonly_fields(None, self.order))
        self.assertNotIn('paid', model_admin.list_editable)
        self.assertIn('discount_amount', model_admin.get_readonly_fields(None, self.order))


    def csrf_token(self, client, order):
        page = client.get(reverse('order:order_detail', args=[order.pk]))
        self.assertEqual(page.status_code, 200)
        self.assertContains(page, f'action="{reverse("order:pay", args=[order.pk])}"')
        self.assertContains(page, 'method="post"')
        match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"',
                          page.content.decode())
        self.assertIsNotNone(match)
        return match.group(1)

    def checkout_response(self, **kwargs):
        return self.session(id='cs_test_fictional', status='open', payment_status='unpaid',
                            amount_total=kwargs['line_items'][0]['price_data']['unit_amount'],
                            metadata=kwargs['metadata'])

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_pay_get_and_head_have_no_side_effects(self, retrieve, create):
        self.client.force_login(self.user)
        before = (self.order.stripe_checkout_session_id, self.order.stripe_checkout_attempt_id)
        self.assertEqual(self.client.get(self.pay).status_code, 405)
        self.assertEqual(self.client.head(self.pay).status_code, 405)
        create.assert_not_called()
        retrieve.assert_not_called()
        self.assert_paid(False)
        self.assertEqual((self.order.stripe_checkout_session_id,
                          self.order.stripe_checkout_attempt_id), before)

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_pay_missing_csrf_token_rejected(self, retrieve, create):
        self.csrf_client.force_login(self.user)
        self.csrf_token(self.csrf_client, self.order)
        self.assertEqual(self.csrf_client.post(self.pay).status_code, 403)
        retrieve.assert_not_called()
        create.assert_not_called()
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_pay_incorrect_csrf_token_rejected(self, retrieve, create):
        self.csrf_client.force_login(self.user)
        valid = self.csrf_token(self.csrf_client, self.order)
        invalid = ('A' if valid[0] != 'A' else 'B') + valid[1:]
        self.assertEqual(self.csrf_client.post(self.pay, {
            'csrfmiddlewaretoken': invalid}).status_code, 403)
        retrieve.assert_not_called()
        create.assert_not_called()
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.create')
    def test_pay_owner_valid_csrf_creates_session(self, create):
        self.csrf_client.force_login(self.user)
        Order.objects.filter(pk=self.order.pk).update(
            stripe_checkout_session_id='', stripe_checkout_attempt_id=None,
            stripe_checkout_attempt_started_at=None, stripe_checkout_amount=None,
        )
        token = self.csrf_token(self.csrf_client, self.order)
        create.assert_not_called()
        create.side_effect = self.checkout_response
        response = self.csrf_client.post(self.pay, {'csrfmiddlewaretoken': token})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, 'https://checkout.stripe.com/fictional')
        create.assert_called_once()
        self.assert_paid(False)
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_fictional')

    @patch('order.views.stripe.checkout.Session.create')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_pay_other_owner_valid_csrf_rejected(self, retrieve, create):
        self.csrf_client.force_login(self.user)
        token = self.csrf_token(self.csrf_client, self.order)
        other = User.objects.create_user(username='fictional_other_owner')
        Order.objects.filter(pk=self.order.pk).update(user=other)
        self.assertEqual(self.csrf_client.post(self.pay, {
            'csrfmiddlewaretoken': token}).status_code, 404)
        retrieve.assert_not_called()
        create.assert_not_called()
        self.assert_paid(False)

    @patch('order.views.stripe.checkout.Session.create')
    def test_guest_checkout_then_explicit_protected_payment(self, create):
        beverage = Beverage.objects.create(name='Fictional beverage', price=Decimal('10.00'),
                                           available=True)
        client = Client(enforce_csrf_checks=True)
        session = client.session
        cart = Cart(SimpleNamespace(session=session))
        cart.add_beverage(beverage, quantity=2)
        session.save()
        checkout_url = reverse('order:order_create')
        page = client.get(checkout_url)
        self.assertEqual(page.status_code, 200)
        match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"',
                          page.content.decode())
        self.assertIsNotNone(match)
        response = client.post(checkout_url, {
            'csrfmiddlewaretoken': match.group(1),
            'full_name': 'Fictional Guest', 'email': 'newguest@example.invalid',
            'phone': '0700000000', 'county': 'Galati', 'city': 'Galati',
            'address': 'Fictional address', 'delivery_method': Order.DeliveryMethod.LIVRARE,
            'payment_method': Order.PaymentMethod.CARD_ONLINE,
        })
        order = Order.objects.get(email='newguest@example.invalid')
        detail = reverse('order:order_detail', args=[order.pk])
        self.assertRedirects(response, detail)
        create.assert_not_called()
        self.assertIsNone(order.user)
        self.assertIn(order.pk, client.session.get('guest_order_ids', []))
        self.assertFalse(order.paid)
        self.assertFalse(order.stripe_checkout_session_id)
        token = self.csrf_token(client, order)
        create.side_effect = self.checkout_response
        response = client.post(reverse('order:pay', args=[order.pk]),
                               {'csrfmiddlewaretoken': token})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, 'https://checkout.stripe.com/fictional')
        create.assert_called_once()
        order.refresh_from_db()
        self.assertFalse(order.paid)
        self.assertEqual(order.stripe_checkout_session_id, 'cs_test_fictional')
        other_client = Client()
        self.assertEqual(other_client.post(reverse('order:pay', args=[order.pk])).status_code, 404)
        create.assert_called_once()

    @patch('order.views.stripe.checkout.Session.create')
    def test_registered_checkout_redirects_to_detail_without_stripe(self, create):
        beverage = Beverage.objects.create(name='Fictional beverage', price=Decimal('10.00'),
                                           available=True)
        self.client.force_login(self.user)
        session = self.client.session
        cart = Cart(SimpleNamespace(session=session))
        cart.add_beverage(beverage, quantity=1)
        session.save()
        response = self.client.post(reverse('order:order_create'), {
            'full_name': 'Fictional Registered', 'email': 'newowner@example.invalid',
            'phone': '0700000000', 'county': 'Galati', 'city': 'Galati',
            'address': 'Fictional address', 'delivery_method': Order.DeliveryMethod.LIVRARE,
            'payment_method': Order.PaymentMethod.CARD_ONLINE,
        })
        order = Order.objects.get(email='newowner@example.invalid')
        self.assertEqual(order.user_id, self.user.pk)
        self.assertRedirects(response, reverse('order:order_detail', args=[order.pk]))
        self.assertFalse(order.paid)
        self.assertFalse(order.stripe_checkout_session_id)
        create.assert_not_called()

    def test_paid_and_cash_orders_do_not_display_payment_form(self):
        self.client.force_login(self.user)
        detail = reverse('order:order_detail', args=[self.order.pk])
        Order.objects.filter(pk=self.order.pk).update(paid=True)
        self.assertNotContains(self.client.get(detail), f'action="{self.pay}"')
        Order.objects.filter(pk=self.order.pk).update(
            paid=False, payment_method=Order.PaymentMethod.NUMERAR)
        self.assertNotContains(self.client.get(detail), f'action="{self.pay}"')
