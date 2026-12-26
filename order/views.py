import stripe

from django.conf import settings
from django.db import transaction
from django.http import Http404, HttpResponse
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from cart.cart import Cart
from .models import Order, OrderItem
from . import payments

def _get_authorized_order(request, order_id, *, lock=False):
    queryset = Order.objects.select_for_update() if lock else Order.objects.all()
    order = get_object_or_404(queryset, id=order_id)

    if order.user_id is not None:
        if request.user.is_authenticated and order.user_id == request.user.id:
            return order
    else:
        guest_order_ids = request.session.get('guest_order_ids', [])

        if order.id in guest_order_ids:
            return order

    raise Http404("Comanda nu a fost gasita.")

def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect('cart:cart_detail')

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        county = request.POST.get('county', '').strip()
        city = request.POST.get('city', '').strip()
        address = request.POST.get('address', '').strip()
        delivery_method = request.POST.get('delivery_method', Order.DeliveryMethod.LIVRARE)
        payment_method = request.POST.get('payment_method', Order.PaymentMethod.NUMERAR)
        delivery_note = cart.get_delivery_note()

        if full_name and email and phone and address:
            discount, discount_amount = cart.get_discount()
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                full_name=full_name,
                email=email,
                phone=phone,
                county=county,
                city=city,
                address=address,
                delivery_method=delivery_method,
                payment_method=payment_method,
                delivery_note=delivery_note,
                discount_code=discount.code if discount else '',
                discount_amount=discount_amount,
                discount_percent=discount.amount if discount and discount.discount_type == 'procent' else None,
            )
            for item in cart:
                if item['kind'] == 'beverage':
                    OrderItem.objects.create(
                        order=order,
                        beverage=item['pizza'],
                        price=item['unit_price'],
                        quantity=item['quantity'],
                    )
                else:
                    order_item = OrderItem.objects.create(
                        order=order,
                        pizza=item['pizza'],
                        size=item.get('size', ''),
                        price=item['unit_price'],
                        quantity=item['quantity'],
                    )
                    order_item.toppings.set(item['toppings'])
            cart.clear()

            if not request.user.is_authenticated:
                guest_order_ids = request.session.get('guest_order_ids', [])
                guest_order_ids.append(order.id)
                request.session['guest_order_ids'] = guest_order_ids

            return redirect('order:order_detail', order_id=order.id)

    initial_full_name = ''
    initial_email = ''
    initial_phone = ''
    initial_county = ''
    initial_city = ''
    initial_address = ''
    if request.user.is_authenticated:
        initial_full_name = request.user.get_full_name() or request.user.username
        initial_email = request.user.email
        profile = getattr(request.user, 'profile', None)
        if profile:
            initial_phone = profile.phone
            initial_county = profile.county
            initial_city = profile.city
            initial_address = profile.address

    discount, discount_amount = cart.get_discount()

    return render(request, 'order/order_create.html', {
        'cart': cart,
        'discount': discount,
        'discount_amount': discount_amount,
        'initial_full_name': initial_full_name,
        'initial_email': initial_email,
        'initial_phone': initial_phone,
        'initial_county': initial_county,
        'initial_city': initial_city,
        'initial_address': initial_address,
    })


def order_detail(request, order_id):
    order = _get_authorized_order(request, order_id)
    return render(request, 'order/order_detail.html', {'order': order})


def _payment_unavailable(request, order):
    return render(request, 'order/payment_not_configured.html', {'order': order}, status=503)


@require_POST
@csrf_protect
def initiate_payment(request, order_id):
    """Reuse a verified Checkout Session or reserve one durable attempt."""
    order = _get_authorized_order(request, order_id)
    if order.paid or order.payment_method != Order.PaymentMethod.CARD_ONLINE:
        return redirect('order:order_detail', order_id=order.pk)

    live = payments.stripe_livemode()
    if live is None:
        # Keep the existing not-configured page for local demos.
        return render(request, 'order/payment_not_configured.html', {'order': order})

    # Persist the attempt before calling Stripe; PostgreSQL row locking prevents
    # concurrent requests from reserving independent checkout attempts.
    with transaction.atomic():
        order = _get_authorized_order(request, order_id, lock=True)
        if order.paid or order.payment_method != Order.PaymentMethod.CARD_ONLINE:
            return redirect('order:order_detail', order_id=order.pk)

        if order.stripe_checkout_session_id:
            try:
                existing = payments.retrieve_session(order.stripe_checkout_session_id)
            except stripe.StripeError:
                return _payment_unavailable(request, order)

            if not payments.valid_session(existing, order, live):
                return _payment_unavailable(request, order)

            if payments.completed_payment(existing):
                payments.mark_paid(order.pk, existing, live)
                return redirect('order:order_detail', order_id=order.pk)

            if (payments.value(existing, 'status') == 'open'
                    and payments.value(existing, 'payment_status') == 'unpaid'):
                url = payments.checkout_url(existing)
                return redirect(url) if url else _payment_unavailable(request, order)

            if (payments.value(existing, 'status') == 'expired'
                    and payments.value(existing, 'payment_status') == 'unpaid'):
                payments.reserve_attempt(order, payments.order_amount(order))
            else:
                # A completed/pending session must not create another charge.
                return _payment_unavailable(request, order)
        elif not payments.new_or_reusable_attempt(order):
            return _payment_unavailable(request, order)

    success_url = request.build_absolute_uri(
        reverse('order:payment_success', args=[order.pk])
    ) + '?session_id={CHECKOUT_SESSION_ID}'
    cancel_url = request.build_absolute_uri(
        reverse('order:order_detail', args=[order.pk])
    )

    try:
        session = payments.create_session(order, success_url, cancel_url)
    except stripe.StripeError:
        # The persisted attempt will be reused on retry, not replaced.
        return _payment_unavailable(request, order)

    with transaction.atomic():
        current = _get_authorized_order(request, order_id, lock=True)
        if current.stripe_checkout_attempt_id != order.stripe_checkout_attempt_id:
            return _payment_unavailable(request, current)
        if not payments.valid_session(session, current, live, allow_unbound=True):
            return _payment_unavailable(request, current)
        if current.paid:
            return redirect('order:order_detail', order_id=current.pk)
        if payments.completed_payment(session):
            payments.mark_paid(current.pk, session, live, allow_unbound=True)
            return redirect('order:order_detail', order_id=current.pk)
        if (payments.value(session, 'status') != 'open'
                or payments.value(session, 'payment_status') != 'unpaid'):
            return _payment_unavailable(request, current)
        url = payments.checkout_url(session)
        if not url:
            return _payment_unavailable(request, current)
        Order.objects.filter(pk=current.pk).update(
            stripe_checkout_session_id=payments.value(session, 'id')
        )

    return redirect(url)


def payment_success(request, order_id):
    """Authorized browser return; shares the same strict payment validator."""
    order = _get_authorized_order(request, order_id)
    session_id = request.GET.get('session_id')
    live = payments.stripe_livemode()

    if (not order.paid
            and order.payment_method == Order.PaymentMethod.CARD_ONLINE
            and session_id
            and session_id == order.stripe_checkout_session_id
            and live is not None):
        try:
            session = payments.retrieve_session(session_id)
        except stripe.StripeError:
            session = None
        if session is not None:
            payments.mark_paid(order.pk, session, live)

    return redirect('order:order_detail', order_id=order.pk)


@csrf_exempt
@require_POST
def stripe_webhook(request):
    """Accept signed Stripe Checkout snapshot events, not browser claims."""
    signing_secret = getattr(settings, 'STRIPE_WEBHOOK_SECRET', '')
    live = payments.stripe_livemode()
    if not signing_secret or live is None:
        return HttpResponse(status=503)

    signature = request.headers.get('Stripe-Signature', '')
    try:
        event = stripe.Webhook.construct_event(
            request.body, signature, signing_secret, tolerance=300
        )
    except (ValueError, stripe.SignatureVerificationError):
        return HttpResponse(status=400)

    event_id = payments.value(event, 'id')
    if not isinstance(event_id, str) or not event_id.startswith('evt_'):
        return HttpResponse(status=400)
    if payments.value(event, 'livemode') is not live:
        return HttpResponse(status=400)
    if payments.value(event, 'type') not in {
        'checkout.session.completed',
        'checkout.session.async_payment_succeeded',
    }:
        return HttpResponse(status=200)

    session = payments.value(payments.value(event, 'data'), 'object')
    if payments.value(session, 'object') != 'checkout.session':
        return HttpResponse(status=400)
    metadata = payments.value(session, 'metadata')
    order_id = payments.value(metadata, 'order_id')
    if (not isinstance(order_id, str) or not order_id.isascii()
            or not order_id.isdecimal() or len(order_id) > 19):
        return HttpResponse(status=200)
    number = int(order_id)
    if not 0 < number <= 2**63 - 1:
        return HttpResponse(status=200)

    result = payments.mark_paid(number, session, live, allow_unbound=True)
    if result == 'mismatch':
        # Do not log event payload, headers, keys or customer data.
        payments.logger.warning('Stripe Checkout session validation mismatch')
        return HttpResponse(status=409)
    # Duplicate, unrelated or not-yet-paid events do not change state.
    return HttpResponse(status=200)
