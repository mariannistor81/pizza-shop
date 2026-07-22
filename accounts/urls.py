from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import EmailVerifiedAuthenticationForm

app_name = 'accounts'

urlpatterns = [
    path('inregistrare/', views.register, name='register'),
    path(
        'autentificare/',
        auth_views.LoginView.as_view(
            template_name='accounts/login.html',
            authentication_form=EmailVerifiedAuthenticationForm,
        ),
        name='login',
    ),
    path('delogare/', auth_views.LogoutView.as_view(), name='logout'),
    path('profil/', views.profile, name='profile'),
    path('verifica/<uidb64>/<token>/', views.verify_email, name='verify_email'),
    path('retrimite-verificare/', views.resend_verification, name='resend_verification'),
]
