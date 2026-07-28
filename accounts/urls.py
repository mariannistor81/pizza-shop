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
]
