from django.shortcuts import render
from product.models import Dish


def home(request):
    featured_pizzas = list(Dish.objects.filter(available=True, featured=True).order_by('?')[:3])
    if len(featured_pizzas) < 3:
        exclude_ids = [d.id for d in featured_pizzas]
        remaining = 3 - len(featured_pizzas)
        extra = list(
            Dish.objects.filter(available=True)
            .exclude(id__in=exclude_ids)
            .order_by('?')[:remaining]
        )
        featured_pizzas += extra
    return render(request, 'home.html', {
        'featured_pizzas': featured_pizzas,
    })