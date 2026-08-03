
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.db.models import Prefetch
from .models import Beverage, Dish, Review, Category

def pizza_list(request):
    categories = list(
        Category.objects.prefetch_related(
            Prefetch('pizzas', queryset=Dish.objects.filter(available=True), to_attr='available_pizzas')
        ).order_by('order', 'name')
    )
    categories = [category for category in categories if category.available_pizzas]
    return render(request, 'product/pizza_list.html', {'categories': categories})

def pizza_detail(request, pk):
    pizza = get_object_or_404(Dish, pk=pk)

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
