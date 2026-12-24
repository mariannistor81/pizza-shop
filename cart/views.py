from django.contrib import messages
from django.http import JsonResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from product.models import Beverage, Dish, DishSize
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
    size = request.POST.get('size', DishSize.MEDIUM)
    cart.add(pizza=pizza, size=size, topping_ids=topping_ids, quantity=quantity)

    beverage_ids = request.POST.getlist('beverages')
    if beverage_ids:
        beverages = Beverage.objects.filter(id__in=beverage_ids, available=True)
        for beverage in beverages:
            cart.add_beverage(beverage, quantity=1)

    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, item_key):
    cart = Cart(request)
    if item_key not in cart.cart:
        raise Http404
    stored_item = cart.cart[item_key]
    quantity = int(request.POST.get('quantity', 1))

    if stored_item.get('kind') == 'beverage':
        beverage = get_object_or_404(Beverage, id=stored_item['beverage_id'])
        cart.add_beverage(beverage, quantity=quantity, update_quantity=True)
    else:
        pizza = get_object_or_404(Dish, id=stored_item['pizza_id'])
        topping_ids = stored_item.get('topping_ids', [])
        size = stored_item.get('size', DishSize.MEDIUM)
        cart.add(pizza=pizza, size=size, topping_ids=topping_ids, quantity=quantity, update_quantity=True)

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
            'discount_amount': f"{cart.get_discount()[1]:.2f}",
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
def cart_remove_discount(request):
    cart = Cart(request)
    cart.remove_discount_code()
    messages.success(request, 'Codul de reducere a fost eliminat.')
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, item_key):
    cart = Cart(request)
    cart.remove(item_key)

    if _is_ajax(request):
        return JsonResponse({
            'total': f"{cart.get_final_total():.2f}",
            'discount_amount': f"{cart.get_discount()[1]:.2f}",
            'count': len(cart),
        })
    return redirect('cart:cart_detail')
