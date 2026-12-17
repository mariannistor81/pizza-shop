from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from order.models import Order
from product.models import Dish
from .forms import RegisterForm, ProfileForm, ProfileDetailsForm
from .models import Profile


def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Specificam explicit backend-ul: de cand am adaugat login cu Google/Facebook
            # (allauth), avem 2 authentication backends configurate, iar Django nu mai poate
            # ghici singur pe care sa-l foloseasca la login() dupa inregistrarea clasica.
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(request, f'Bine ai venit, {user.first_name or user.username}!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        details_form = ProfileDetailsForm(request.POST, instance=profile_obj)
        if form.is_valid() and details_form.is_valid():
            form.save()
            details_form.save()
            messages.success(request, 'Profilul a fost actualizat.')
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=request.user)
        details_form = ProfileDetailsForm(instance=profile_obj)

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'accounts/profile.html', {
        'form': form,
        'details_form': details_form,
        'orders': orders,
    })


@login_required
def favorites(request):
    pizzas = list(
        Dish.objects.filter(favorited_by__user=request.user).order_by('-favorited_by__created_at')
    )
    for pizza in pizzas:
        pizza.is_favorited = True

    return render(request, 'accounts/favorites.html', {'pizzas': pizzas})
