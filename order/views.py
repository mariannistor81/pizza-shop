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
            )
            for item in cart:
                order_item = OrderItem.objects.create(
                    order=order,
                    pizza=item['pizza'],
                    price=item['unit_price'],
                    quantity=item['quantity'],
                )
                order_item.toppings.set(item['toppings'])
            cart.clear()
            return redirect('order:order_detail', order_id=order.id)

    return render(request, 'order/order_create.html', {'cart': cart})


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order/order_detail.html', {'order': order})
