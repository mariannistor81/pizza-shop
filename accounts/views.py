from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode

from order.models import Order
from .forms import RegisterForm, ProfileForm, ProfileDetailsForm, ResendVerificationForm
from .models import Profile


def _send_verification_email(request, user):
    uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    verify_path = reverse('accounts:verify_email', kwargs={'uidb64': uidb64, 'token': token})
    verify_url = request.build_absolute_uri(verify_path)

    subject = 'Confirma-ti contul Pizzashop'
    body = render_to_string('accounts/emails/verify_email.txt', {
        'user': user,
        'verify_url': verify_url,
    })
    send_mail(subject, body, None, [user.email], fail_silently=False)


def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            _send_verification_email(request, user)
            messages.success(
                request,
                f'Ti-am trimis un email de confirmare la {user.email}. '
                'Acceseaza linkul din email ca sa iti activezi contul si sa te poti autentifica.'
            )
            return redirect('accounts:login')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def verify_email(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        login(request, user)
        messages.success(request, 'Contul tau a fost confirmat. Bine ai venit!')
        return redirect('home')

    messages.error(request, 'Linkul de confirmare este invalid sau a expirat. Poti cere unul nou mai jos.')
    return redirect('accounts:resend_verification')


def resend_verification(request):
    if request.method == 'POST':
        form = ResendVerificationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user = User.objects.filter(email__iexact=email, is_active=False).first()
            if user:
                _send_verification_email(request, user)
            # Mesaj generic, indiferent daca emailul exista, ca sa nu se poata ghici ce conturi exista.
            messages.success(
                request,
                'Daca exista un cont neconfirmat cu acest email, am retrimis linkul de confirmare.'
            )
            return redirect('accounts:login')
    else:
        form = ResendVerificationForm()

    return render(request, 'accounts/resend_verification.html', {'form': form})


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
