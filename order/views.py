import stripe

from django.conf import settings
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from cart.cart import Cart
from .models import Order, OrderItem

def _get_authorized_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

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

            if order.payment_method == Order.PaymentMethod.CARD_ONLINE:
                return redirect('order:pay', order_id=order.id)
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


def initiate_payment(request, order_id):
    """
    Creeaza o sesiune Stripe Checkout pentru comanda si redirectioneaza clientul
    pe pagina de plata gazduita de Stripe. Nicio informatie de card nu trece prin
    serverul nostru - Stripe se ocupa de tot.
    """
    order = _get_authorized_order(request, order_id)

    if order.paid:
        return redirect('order:order_detail', order_id=order.id)

    if not settings.STRIPE_SECRET_KEY:
        return render(request, 'order/payment_not_configured.html', {'order': order})

    stripe.api_key = settings.STRIPE_SECRET_KEY

    success_url = request.build_absolute_uri(
        reverse('order:payment_success', args=[order.id])
    ) + '?session_id={CHECKOUT_SESSION_ID}'
    cancel_url = request.build_absolute_uri(reverse('order:order_detail', args=[order.id]))

    session = stripe.checkout.Session.create(
        mode='payment',
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'ron',
                'product_data': {'name': f'Comanda #{order.id} - Pizzashop'},
                'unit_amount': int(order.get_grand_total() * 100),
            },
            'quantity': 1,
        }],
        success_url=success_url,
        cancel_url=cancel_url,
        metadata={'order_id': str(order.id)},
    )

    order.stripe_checkout_session_id = session.id
    order.save(update_fields=['stripe_checkout_session_id'])

    return redirect(session.url)


def payment_success(request, order_id):
    """
    Pagina de intoarcere dupa Stripe Checkout. Nu are incredere in simplul fapt ca
    userul a ajuns aici (link-ul ar putea fi vizitat manual) - verifica direct la
    Stripe, prin session_id, ca plata chiar a fost efectuata, inainte sa marcheze
    comanda ca platita.
    """
    order = _get_authorized_order(request, order_id)
    session_id = request.GET.get('session_id')

    if not order.paid and session_id and settings.STRIPE_SECRET_KEY:
        stripe.api_key = settings.STRIPE_SECRET_KEY
        try:
            session = stripe.checkout.Session.retrieve(session_id)
        except stripe.error.StripeError:
            session = None

        # session.metadata e un StripeObject, nu un dict simplu - nu are metoda .get(),
        # de-aia luam valoarea prin getattr (echivalentul sigur pentru "cheie lipsa").
        metadata_order_id = getattr(session.metadata, 'order_id', None) if session else None

        if (
            session
            and session.payment_status == 'paid'
            and metadata_order_id == str(order.id)
        ):
            order.paid = True
            order.save(update_fields=['paid'])

    return redirect('order:order_detail', order_id=order.id)
