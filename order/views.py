from django.shortcuts import render, redirect, get_object_or_404

from cart.cart import Cart
from .models import Order, OrderItem


def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect('cart:cart_detail')

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        county = request.POST.get('county', '').strip()
        city = request.POST.get('city', '').strip()
        address = request.POST.get('address', '').strip()
        delivery_method = request.POST.get('delivery_method', Order.DeliveryMethod.LIVRARE)
        payment_method = request.POST.get('payment_method', Order.PaymentMethod.NUMERAR)
        delivery_note = cart.get_delivery_note()

        if full_name and phone and address:
            discount, discount_amount = cart.get_discount()
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                full_name=full_name,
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
            return redirect('order:order_detail', order_id=order.id)

    initial_full_name = ''
    initial_phone = ''
    initial_county = ''
    initial_city = ''
    initial_address = ''
    if request.user.is_authenticated:
        initial_full_name = request.user.get_full_name() or request.user.username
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
        'initial_phone': initial_phone,
        'initial_county': initial_county,
        'initial_city': initial_city,
        'initial_address': initial_address,
    })


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order/order_detail.html', {'order': order})
