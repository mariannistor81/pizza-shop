"""Ephemeral-only PostgreSQL concurrency checks with simulated Stripe."""
import hashlib
import hmac
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from unittest.mock import patch
from uuid import uuid4

from django.contrib.auth import get_user_model
from django.db import DatabaseError, connection, connections, transaction
from django.test import Client, TransactionTestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from order import payments
from order.models import Order, OrderItem


@override_settings(
    STRIPE_SECRET_KEY='sk_test_fake',
    STRIPE_WEBHOOK_SECRET='whsec_fictional',
    STRIPE_PAYMENT_MODE='test',
)
class PostgreSQLPaymentConcurrencyTests(TransactionTestCase):
    def setUp(self):
        self.assertEqual(connection.vendor, 'postgresql')
        self.assertTrue(connection.features.has_select_for_update)
        self.user = get_user_model().objects.create_user(username='fictional_concurrent_owner')
        self.order = Order.objects.create(
            user=self.user, full_name='Fictional concurrent customer',
            email='concurrency@example.invalid', phone='0700000000',
            address='Fictional address', payment_method=Order.PaymentMethod.CARD_ONLINE,
        )
        OrderItem.objects.create(order=self.order, price=Decimal('10.00'), quantity=2)
        self.pay = reverse('order:pay', args=[self.order.pk])
        self.detail = reverse('order:order_detail', args=[self.order.pk])
        self.webhook = reverse('order:stripe_webhook')

    def worker(self, fn):
        # Separate Django connection per thread. Close it before test DB deletion.
        connections.close_all()
        try:
            return fn()
        finally:
            connections.close_all()

    def authenticated_client(self):
        client = Client()
        client.force_login(self.user)
        return client

    def session(self, attempt, *, paid=False):
        return {
            'id': 'cs_test_concurrency', 'object': 'checkout.session',
            'status': 'complete' if paid else 'open',
            'payment_status': 'paid' if paid else 'unpaid',
            'livemode': False, 'mode': 'payment', 'currency': 'ron',
            'amount_total': 2000, 'metadata': {
                'order_id': str(self.order.pk), 'attempt_id': str(attempt),
            },
            'url': 'https://checkout.stripe.com/fictional',
        }

    def send_event(self, session, event_id):
        event = {
            'id': event_id, 'object': 'event',
            'type': 'checkout.session.completed', 'livemode': False,
            'data': {'object': session},
        }
        raw = json.dumps(event, separators=(',', ':')).encode()
        stamp = str(int(time.time()))
        signature = hmac.new(
            b'whsec_fictional', stamp.encode()+b'.'+raw, hashlib.sha256
        ).hexdigest()
        return Client(enforce_csrf_checks=True).post(
            self.webhook, raw, content_type='application/json',
            HTTP_STRIPE_SIGNATURE=f't={stamp},v1={signature}',
        ).status_code

    def test_pg_row_lock_is_real(self):
        def try_lock():
            try:
                with transaction.atomic():
                    Order.objects.select_for_update(nowait=True).get(pk=self.order.pk)
            except DatabaseError as exc:
                return getattr(exc.__cause__, 'sqlstate', None)
            return 'LOCK_NOT_ENFORCED'
        with ThreadPoolExecutor(max_workers=1) as pool:
            with transaction.atomic():
                Order.objects.select_for_update().get(pk=self.order.pk)
                future = pool.submit(self.worker, try_lock)
                self.assertEqual(future.result(timeout=30), '55P03')
        print('[PASS] PG-01 | PostgreSQL prevents competing NOWAIT row lock', flush=True)

    def test_concurrent_payment_initiations_share_persisted_idempotency(self):
        barrier = threading.Barrier(2, timeout=30)
        seen = []
        guard = threading.Lock()

        def create_session(**kwargs):
            with guard:
                seen.append((kwargs['idempotency_key'], dict(kwargs['metadata']),
                             kwargs['line_items'][0]['price_data']['unit_amount']))
            # Both calls must use the DB-reserved attempt before returning.
            barrier.wait()
            return self.session(kwargs['metadata']['attempt_id'])

        def post(client):
            response = client.post(self.pay)
            return response.status_code, getattr(response, 'url', '')

        clients = [self.authenticated_client(), self.authenticated_client()]
        with patch('order.views.stripe.checkout.Session.create', side_effect=create_session) as create:
            with patch('order.views.stripe.checkout.Session.retrieve') as retrieve:
                with ThreadPoolExecutor(max_workers=2) as pool:
                    futures = [pool.submit(self.worker, lambda c=c: post(c)) for c in clients]
                    results = [f.result(timeout=45) for f in futures]
                retrieve.assert_not_called()
            self.assertEqual(create.call_count, 2)
        self.assertEqual(results, [(302, 'https://checkout.stripe.com/fictional')]*2)
        self.assertEqual(len(seen), 2)
        self.assertEqual(seen[0], seen[1])
        self.order.refresh_from_db()
        self.assertIsNotNone(self.order.stripe_checkout_attempt_id)
        self.assertEqual(seen[0][0], f'pizzashop-checkout-{self.order.stripe_checkout_attempt_id}')
        self.assertEqual(seen[0][2], 2000)
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_concurrency')
        self.assertFalse(self.order.paid)
        print('[PASS] PG-02 | Concurrent requests share one persisted attempt and idempotency key', flush=True)

    def test_concurrent_signed_webhooks_mark_paid_exactly_once(self):
        attempt = uuid4()
        Order.objects.filter(pk=self.order.pk).update(
            stripe_checkout_attempt_id=attempt,
            stripe_checkout_attempt_started_at=timezone.now(),
            stripe_checkout_amount=2000,
            stripe_checkout_session_id='cs_test_concurrency',
        )
        session = self.session(attempt, paid=True)
        barrier = threading.Barrier(2, timeout=30)
        outcomes = []
        guard = threading.Lock()
        original = payments.mark_paid

        def mark(*args, **kwargs):
            barrier.wait()
            outcome = original(*args, **kwargs)
            with guard:
                outcomes.append(outcome)
            return outcome

        with patch('order.views.payments.mark_paid', side_effect=mark):
            with ThreadPoolExecutor(max_workers=2) as pool:
                futures = [pool.submit(self.worker, lambda i=i: self.send_event(
                    session, f'evt_fictional_{i}')) for i in range(2)]
                result = [f.result(timeout=45) for f in futures]
        self.assertEqual(result, [200, 200])
        self.assertCountEqual(outcomes, ['paid', 'already_paid'])
        self.order.refresh_from_db()
        self.assertTrue(self.order.paid)
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_concurrency')
        print('[PASS] PG-03 | Concurrent signed webhook transition occurs exactly once', flush=True)

    def test_webhook_before_session_create_returns(self):
        reserved = threading.Event()
        webhook_done = threading.Event()
        info = {}
        client = self.authenticated_client()

        def create_session(**kwargs):
            info.update(kwargs['metadata'])
            reserved.set()
            if not webhook_done.wait(timeout=30):
                raise AssertionError('Webhook did not finish in time')
            return self.session(info['attempt_id'], paid=False)

        def post():
            response = client.post(self.pay)
            return response.status_code, getattr(response, 'url', '')

        def webhook():
            try:
                if not reserved.wait(timeout=30):
                    raise AssertionError('Checkout attempt was not reserved')
                current = Order.objects.get(pk=self.order.pk)
                self.assertEqual(str(current.stripe_checkout_attempt_id), info['attempt_id'])
                self.assertEqual(current.stripe_checkout_amount, 2000)
                self.assertFalse(current.stripe_checkout_session_id)
                return self.send_event(
                    self.session(info['attempt_id'], paid=True), 'evt_fictional_early'
                )
            finally:
                webhook_done.set()

        with patch('order.views.stripe.checkout.Session.create', side_effect=create_session) as create:
            with ThreadPoolExecutor(max_workers=2) as pool:
                f1 = pool.submit(self.worker, post)
                f2 = pool.submit(self.worker, webhook)
                self.assertEqual(f2.result(timeout=45), 200)
                self.assertEqual(f1.result(timeout=45), (302, self.detail))
            create.assert_called_once()
        self.order.refresh_from_db()
        self.assertTrue(self.order.paid)
        self.assertEqual(self.order.stripe_checkout_session_id, 'cs_test_concurrency')
        print('[PASS] PG-04 | Early verified webhook preserves paid state after create response', flush=True)
