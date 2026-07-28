from django.contrib import messages
from django.http import JsonResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from product.models import Dish
from .cart import Cart


def _is_ajax(request):
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest'


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


@require_POST
def cart_add(request, pizza_id):
    cart = Cart(request)
    pizza = get_object_or_404(Dish, id=pizza_id, available=True)
    quantity = int(request.POST.get('quantity', 1))
    topping_ids = request.POST.getlist('toppings')
    cart.add(pizza=pizza, topping_ids=topping_ids, quantity=quantity)
    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, item_key):
    cart = Cart(request)
    if item_key not in cart.cart:
        raise Http404
    pizza = get_object_or_404(Dish, id=cart.cart[item_key]['pizza_id'])
    topping_ids = cart.cart[item_key]['topping_ids']
    quantity = int(request.POST.get('quantity', 1))
    cart.add(pizza=pizza, topping_ids=topping_ids, quantity=quantity, update_quantity=True)

    if _is_ajax(request):
        removed = item_key not in cart.cart
        subtotal = None
        if not removed:
            item = cart.cart[item_key]
            subtotal = float(item['unit_price']) * item['quantity']
        return JsonResponse({
            'removed': removed,
            'subtotal': f"{subtotal:.2f}" if subtotal is not None else None,
            'total': f"{cart.get_final_total():.2f}",
            'count': len(cart),
        })
    return redirect('cart:cart_detail')


@require_POST
def cart_set_delivery_note(request):
    cart = Cart(request)
    note = request.POST.get('note', '')
    cart.set_delivery_note(note)

    if _is_ajax(request):
        return JsonResponse({'note': cart.get_delivery_note()})
    return redirect('cart:cart_detail')


@require_POST
def cart_apply_discount(request):
    cart = Cart(request)
    code = request.POST.get('code', '')
    success, message = cart.apply_discount_code(code)

    if _is_ajax(request):
        discount, discount_amount = cart.get_discount()
        return JsonResponse({
            'success': success,
            'message': message,
            'code': discount.code if discount else '',
            'discount_amount': f"{discount_amount:.2f}",
            'final_total': f"{cart.get_final_total():.2f}",
        })

    if not success:
        messages.error(request, message)
    else:
        messages.success(request, message)
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, item_key):
    cart = Cart(request)
    cart.remove(item_key)

    if _is_ajax(request):
        return JsonResponse({
            'total': f"{cart.get_final_total():.2f}",
            'count': len(cart),
        })
    return redirect('cart:cart_detail')
