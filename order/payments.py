"""Server-side Stripe Checkout validation. No card data is handled locally."""

import logging
from datetime import timedelta
from decimal import Decimal
from urllib.parse import urlsplit
from uuid import uuid4

import stripe
from django.conf import settings
from django.db import transaction
from django.utils import timezone

from .models import Order

logger = logging.getLogger(__name__)
CURRENCY = 'ron'
# Stripe retains API-v1 idempotency keys for at least 24 hours. Never blindly
# retry an unbound attempt close to/after that limit; reconcile it manually.
ATTEMPT_RETRY_WINDOW = timedelta(hours=23)


def value(obj, key, default=None):
    """Accept Stripe SDK objects and dictionaries without assuming .get()."""
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def stripe_livemode():
    key = getattr(settings, 'STRIPE_SECRET_KEY', '') or ''
    if key.startswith(('sk_test_', 'rk_test_')):
        live = False
    elif key.startswith(('sk_live_', 'rk_live_')):
        live = True
    else:
        return None
    configured = getattr(settings, 'STRIPE_PAYMENT_MODE', None)
    if configured is not None and configured != ('live' if live else 'test'):
        return None
    return live


def order_amount(order):
    total = order.get_grand_total()
    minor = Decimal(total) * 100
    if minor <= 0 or minor > 99_999_999 or minor != minor.to_integral_value():
        return None
    return int(minor)


def valid_session(session, order, live, *, allow_unbound=False):
    """Match Stripe's authoritative session to the stored order/attempt."""
    if session is None or live is None:
        return False
    if order.payment_method != Order.PaymentMethod.CARD_ONLINE:
        return False
    session_id = value(session, 'id')
    if not isinstance(session_id, str) or not session_id or len(session_id) > 255:
        return False
    prefix = 'cs_live_' if live else 'cs_test_'
    if not session_id.startswith(prefix):
        return False
    if order.stripe_checkout_session_id:
        if session_id != order.stripe_checkout_session_id:
            return False
    elif not (allow_unbound and order.stripe_checkout_attempt_id):
        return False

    metadata = value(session, 'metadata')
    if value(metadata, 'order_id') != str(order.pk):
        return False
    if order.stripe_checkout_attempt_id:
        if value(metadata, 'attempt_id') != str(order.stripe_checkout_attempt_id):
            return False

    current_amount = order_amount(order)
    expected_amount = order.stripe_checkout_amount
    # Legacy saved sessions have no snapshot. Require all other checks and the
    # current server-side amount. Never permit a legacy unbound session.
    if expected_amount is None:
        expected_amount = current_amount
    amount = value(session, 'amount_total')
    return (
        current_amount is not None
        and expected_amount == current_amount
        and type(amount) is int
        and amount == expected_amount
        and value(session, 'currency') == CURRENCY
        and value(session, 'mode') == 'payment'
        and value(session, 'livemode') is live
    )


def completed_payment(session):
    return (
        value(session, 'status') == 'complete'
        and value(session, 'payment_status') == 'paid'
    )


def mark_paid(order_id, session, live, *, allow_unbound=False):
    """Atomic, idempotent transition; no email or external side effect."""
    with transaction.atomic():
        order = Order.objects.select_for_update().filter(pk=order_id).first()
        if order is None:
            return 'unknown'
        if not valid_session(session, order, live, allow_unbound=allow_unbound):
            return 'mismatch'
        if not completed_payment(session):
            return 'unpaid'
        if order.paid:
            return 'already_paid'
        # A signed notification may arrive before the create response is stored.
        # Only the exact persisted attempt UUID can bind an unbound session.
        Order.objects.filter(pk=order.pk, paid=False).update(
            paid=True,
            stripe_checkout_session_id=value(session, 'id'),
        )
        return 'paid'


def reserve_attempt(order, amount):
    attempt = uuid4()
    started_at = timezone.now()
    Order.objects.filter(pk=order.pk).update(
        stripe_checkout_attempt_id=attempt,
        stripe_checkout_attempt_started_at=started_at,
        stripe_checkout_amount=amount,
        stripe_checkout_session_id='',
    )
    order.stripe_checkout_attempt_id = attempt
    order.stripe_checkout_attempt_started_at = started_at
    order.stripe_checkout_amount = amount
    order.stripe_checkout_session_id = ''


def new_or_reusable_attempt(order):
    """Call while holding the order row lock. Save before any Stripe POST."""
    amount = order_amount(order)
    if amount is None:
        return False
    if order.stripe_checkout_attempt_id is None:
        reserve_attempt(order, amount)
        return True
    started_at = order.stripe_checkout_attempt_started_at
    return (
        started_at is not None
        and timedelta(0) <= timezone.now() - started_at < ATTEMPT_RETRY_WINDOW
        and order.stripe_checkout_amount == amount
        and not order.stripe_checkout_session_id
    )


def checkout_url(session):
    url = value(session, 'url')
    if not isinstance(url, str):
        return None
    try:
        parsed = urlsplit(url)
    except ValueError:
        return None
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
        return None
    return url


def retrieve_session(session_id):
    return stripe.checkout.Session.retrieve(
        session_id, api_key=settings.STRIPE_SECRET_KEY
    )


def create_session(order, success_url, cancel_url):
    return stripe.checkout.Session.create(
        api_key=settings.STRIPE_SECRET_KEY,
        idempotency_key=f'pizzashop-checkout-{order.stripe_checkout_attempt_id}',
        mode='payment',
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': CURRENCY,
                'product_data': {'name': f'Comanda #{order.pk} - Pizzashop'},
                'unit_amount': order.stripe_checkout_amount,
            },
            'quantity': 1,
        }],
        success_url=success_url,
        cancel_url=cancel_url,
        metadata={
            'order_id': str(order.pk),
            'attempt_id': str(order.stripe_checkout_attempt_id),
        },
    )
