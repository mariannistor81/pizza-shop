from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('inregistrare/', views.register, name='register'),
    path(
        'autentificare/',
        auth_views.LoginView.as_view(template_name='accounts/login.html'),
        name='login',
    ),
    path('delogare/', auth_views.LogoutView.as_view(), name='logout'),
    path('profil/', views.profile, name='profile'),
    path('favorite/', views.favorites, name='favorites'),

    # Parola uitata (Django trimite un email cu un link unic, valabil temporar, ca sa
    # setezi o parola noua - fara sa fie nevoie de intrebari secrete sau alte trucuri).
    path(
        'parola-uitata/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset_form.html',
            email_template_name='accounts/password_reset_email.txt',
            subject_template_name='accounts/password_reset_subject.txt',
            success_url='/cont/parola-uitata/trimis/',
        ),
        name='password_reset',
    ),
    path(
        'parola-uitata/trimis/',
        auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),
        name='password_reset_done',
    ),
    path(
        'resetare-parola/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html',
            success_url='/cont/resetare-parola/finalizat/',
        ),
        name='password_reset_confirm',
    ),
    path(
        'resetare-parola/finalizat/',
        auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),
        name='password_reset_complete',
    ),
]
