
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.db.models import Prefetch
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from .models import Beverage, Dish, Favorite, ProductType, Review, Category, get_favorite_pizza_ids

def pizza_list(request):
    product_types = list(
        ProductType.objects.prefetch_related(
            Prefetch(
                'categories',
                queryset=Category.objects.prefetch_related(
                    Prefetch('pizzas', queryset=Dish.objects.filter(available=True), to_attr='available_pizzas')
                ).order_by('order', 'name'),
            )
        ).order_by('order', 'name')
    )

    favorite_ids = get_favorite_pizza_ids(request.user)
    for product_type in product_types:
        product_type.visible_categories = [
            category for category in product_type.categories.all() if category.available_pizzas
        ]
        for category in product_type.visible_categories:
            for pizza in category.available_pizzas:
                pizza.is_favorited = pizza.id in favorite_ids

    product_types = [pt for pt in product_types if pt.visible_categories]

    return render(request, 'product/pizza_list.html', {'product_types': product_types})

def pizza_detail(request, pk):
    pizza = get_object_or_404(Dish, pk=pk)
    pizza.is_favorited = pizza.id in get_favorite_pizza_ids(request.user)

    review_submitted = False
    submitted_review_id = request.GET.get('review_submitted')
    if submitted_review_id:
        review_submitted = Review.objects.filter(
            id=submitted_review_id, pizza=pizza, approved=False
        ).exists()

    beverages = Beverage.objects.filter(available=True)

    return render(request, 'product/pizza_detail.html', {
        'pizza': pizza,
        'review_submitted': review_submitted,
        'beverages': beverages,
    })


@login_required
@require_POST
def toggle_favorite(request, pk):
    pizza = get_object_or_404(Dish, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, pizza=pizza)
    if not created:
        favorite.delete()

    is_favorited = created

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'is_favorited': is_favorited})

    next_url = request.POST.get('next')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('product:pizza_list')


def add_review(request, pk):
    pizza = get_object_or_404(Dish, pk=pk)
    if request.method == 'POST':
        review = Review.objects.create(
            pizza=pizza,
            user=request.user if request.user.is_authenticated else None,
            guest_name=request.POST.get('username', '').strip(),
            rating=request.POST.get('rating', 5),
            comment=request.POST.get('comment', ''),
        )
        return redirect(f"{reverse('product:pizza_detail', args=[pizza.pk])}?review_submitted={review.id}")
    return redirect('product:pizza_detail', pk=pizza.pk)
