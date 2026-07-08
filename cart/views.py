from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from product.models import Pizza
from .cart import Cart


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


@require_POST
def cart_add(request, pizza_id):
    cart = Cart(request)
    pizza = get_object_or_404(Pizza, id=pizza_id, available=True)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(pizza=pizza, quantity=quantity)
    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, pizza_id):
    cart = Cart(request)
    pizza = get_object_or_404(Pizza, id=pizza_id)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(pizza=pizza, quantity=quantity, update_quantity=True)
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, pizza_id):
    cart = Cart(request)
    pizza = get_object_or_404(Pizza, id=pizza_id)
    cart.remove(pizza)
    return redirect('cart:cart_detail')
