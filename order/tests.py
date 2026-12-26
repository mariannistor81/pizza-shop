
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from cart.cart import Cart
from product.models import Beverage

from .models import Order, OrderItem


class OrderAuthorizationTests(TestCase):

    # Prepare the test data before each test execution.
    # Create two registered users, their individual orders,
    # and a guest order without an associated user account.
    def setUp(self):
        self.user_a = User.objects.create_user(
            username='client_a',
            password='TestPassword123!'
        )

        self.user_b = User.objects.create_user(
            username='client_b',
            password='TestPassword123!'
        )

        self.order_a = Order.objects.create(
            user=self.user_a,
            full_name='Client A',
            email='client_a@example.com',
            phone='0700000001',
            address='Adresa test A'
        )

        self.order_b = Order.objects.create(
            user=self.user_b,
            full_name='Client B',
            email='client_b@example.com',
            phone='0700000002',
            address='Adresa test B'
        )

        self.guest_order = Order.objects.create(
            user=None,
            full_name='Guest Client',
            email='guest@example.com',
            phone='0700000003',
            address='Adresa test Guest'
        )

    # TC-01: Verify that an authenticated user can access
    # their own order and receives an HTTP 200 response.
    def test_user_can_access_own_order(self):
        self.client.force_login(self.user_a)

        url = reverse(
            'order:order_detail',
            args=[self.order_a.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    # TC-02: Verify that an authenticated user cannot access
    # another user's order and receives an HTTP 404 response.
    def test_user_cannot_access_other_users_order(self):
        self.client.force_login(self.user_a)

        url = reverse(
            'order:order_detail',
            args=[self.order_b.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    # TC-03: Verify that an unauthenticated visitor cannot
    # access an order belonging to a registered user.
    # Expected result: HTTP 404.
    def test_anonymous_user_cannot_access_registered_users_order(self):
        url = reverse(
            'order:order_detail',
            args=[self.order_a.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    # TC-04: Verify that requesting a nonexistent order
    # returns an HTTP 404 response.
    def test_user_cannot_access_nonexistent_order(self):
        self.client.force_login(self.user_a)

        url = reverse(
            'order:order_detail',
            args=[999999]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    # TC-05: Verify that a guest user can access their own
    # order when the order ID is stored in their session.
    # Expected result: HTTP 200.
    def test_guest_can_access_own_order(self):
        session = self.client.session
        session['guest_order_ids'] = [self.guest_order.id]
        session.save()

        url = reverse(
            'order:order_detail',
            args=[self.guest_order.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    # TC-06: Verify that a guest user cannot access an order
    # that is not associated with their current session.
    # Expected result: HTTP 404.
    def test_guest_cannot_access_other_guests_order(self):
        url = reverse(
            'order:order_detail',
            args=[self.guest_order.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    # TC-07: Verify that an authenticated user cannot initiate
    # a Stripe payment for an order belonging to another user.
    # Expected result: HTTP 404.
    def test_user_cannot_initiate_payment_for_other_users_order(self):
        self.client.force_login(self.user_a)

        url = reverse(
            'order:pay',
            args=[self.order_b.id]
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)

    # TC-08: Verify that an authenticated user cannot access
    # the payment confirmation endpoint of another user's order.
    # Also verify that the order remains unpaid in the database.
    # Expected result: HTTP 404 and paid=False.
    def test_user_cannot_access_other_users_payment_success(self):
        self.client.force_login(self.user_a)

        url = reverse(
            'order:payment_success',
            args=[self.order_b.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

        self.order_b.refresh_from_db()
        self.assertFalse(self.order_b.paid)

    # TC-09A: Verify that an authenticated user can initiate
    # a Stripe payment for their own order.
    # Check the redirect URL, the Stripe session creation,
    # and the session ID stored in the database.
    # The Stripe API response is mocked to avoid real transactions.
    @override_settings(STRIPE_SECRET_KEY='sk_test_fake')
    @patch('order.views.stripe.checkout.Session.create')
    def test_user_can_initiate_payment_for_own_order(self, mock_create):
        self.client.force_login(self.user_a)

        self.order_a.payment_method = Order.PaymentMethod.CARD_ONLINE
        self.order_a.save(update_fields=['payment_method'])

        OrderItem.objects.create(order=self.order_a, price=Decimal('10.00'), quantity=1)

        mock_create.side_effect = lambda **kwargs: SimpleNamespace(
            id='cs_test_123',
            url='https://checkout.stripe.com/test-session',
            status='open', payment_status='unpaid',
            currency='ron', amount_total=1000, mode='payment', livemode=False,
            metadata=SimpleNamespace(**kwargs['metadata']),
        )

        url = reverse(
            'order:pay',
            args=[self.order_a.id]
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            'https://checkout.stripe.com/test-session'
        )

        mock_create.assert_called_once()

        self.order_a.refresh_from_db()
        self.assertEqual(
            self.order_a.stripe_checkout_session_id,
            'cs_test_123'
        )

    # TC-09B: Verify that an authenticated user can confirm
    # a successful Stripe payment for their own order.
    # Check the redirect to the order details page and verify
    # that the order is marked as paid in the database.
    # The Stripe API response is mocked to avoid real transactions.
    @override_settings(STRIPE_SECRET_KEY='sk_test_fake')
    @patch('order.views.stripe.checkout.Session.retrieve')
    def test_user_can_confirm_payment_for_own_order(self, mock_retrieve):
        self.client.force_login(self.user_a)

        self.order_a.payment_method = Order.PaymentMethod.CARD_ONLINE
        self.order_a.stripe_checkout_session_id = 'cs_test_123'
        self.order_a.save()

        OrderItem.objects.create(order=self.order_a, price=Decimal('10.00'), quantity=1)

        mock_retrieve.return_value = SimpleNamespace(
            id='cs_test_123',
            status='complete', payment_status='paid',
            currency='ron', amount_total=1000, mode='payment', livemode=False,
            metadata=SimpleNamespace(
                order_id=str(self.order_a.id)
            )
        )

        url = reverse(
            'order:payment_success',
            args=[self.order_a.id]
        )

        response = self.client.get(
            url,
            {'session_id': 'cs_test_123'}
        )

        self.assertRedirects(
            response,
            reverse(
                'order:order_detail',
                args=[self.order_a.id]
            )
        )

        mock_retrieve.assert_called_once_with('cs_test_123', api_key='sk_test_fake')

        self.order_a.refresh_from_db()
        self.assertTrue(self.order_a.paid)

    # TC-10: Verify that a guest user can place an order
    # and that the order ID is automatically stored in their session.
    # Check the created order, its items, and the cleared cart.
    # Verify that the original guest can access the order
    # while another guest with a separate session cannot.
    def test_guest_checkout_assigns_order_to_session(self):
        beverage = Beverage.objects.create(
            name='Test Cola',
            price=Decimal('10.00'),
            available=True
        )

        session = self.client.session
        request = SimpleNamespace(session=session)

        cart = Cart(request)
        cart.add_beverage(beverage, quantity=2)
        session.save()

        response = self.client.post(
            reverse('order:order_create'),
            {
                'full_name': 'Guest Checkout Test',
                'email': 'checkout@example.com',
                'phone': '0700000004',
                'county': 'Galati',
                'city': 'Galati',
                'address': 'Test Street 10',
                'delivery_method': Order.DeliveryMethod.LIVRARE,
                'payment_method': Order.PaymentMethod.NUMERAR,
            }
        )

        order = Order.objects.get(
            email='checkout@example.com'
        )

        self.assertIsNone(order.user)

        order_item = OrderItem.objects.get(order=order)

        self.assertEqual(order_item.beverage, beverage)
        self.assertEqual(order_item.quantity, 2)
        self.assertEqual(order_item.price, Decimal('10.00'))

        self.assertIn(
            order.id,
            self.client.session.get('guest_order_ids', [])
        )

        self.assertEqual(
            self.client.session.get('cart'),
            {}
        )

        url = reverse(
            'order:order_detail',
            args=[order.id]
        )

        self.assertRedirects(response, url)

        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        other_client = Client()
        response = other_client.get(url)

        self.assertEqual(response.status_code, 404)
