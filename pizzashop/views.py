from django.shortcuts import render
from product.models import Pizza
from future.models import Post


def home(request):
    featured_pizzas = Pizza.objects.filter(available=True)[:3]
    latest_post = Post.objects.filter(published=True).first()
    return render(request, 'home.html', {
        'featured_pizzas': featured_pizzas,
        'latest_post': latest_post,
    })
