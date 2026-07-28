from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from order.models import Order
from .forms import RegisterForm, ProfileForm, ProfileDetailsForm
from .models import Profile


def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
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
