from django.shortcuts import render
from product.models import Dish


def home(request):
    featured_pizzas = Dish.objects.filter(available=True)[:3]
    return render(request, 'home.html', {
        'featured_pizzas': featured_pizzas,
    })
