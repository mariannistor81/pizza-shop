from django.urls import path
from . import views

app_name = 'order'

urlpatterns = [
    path('create/', views.order_create, name='order_create'),
    path('stripe/webhook/', views.stripe_webhook, name='stripe_webhook'),
    path('<int:order_id>/', views.order_detail, name='order_detail'),
    path('<int:order_id>/plateste/', views.initiate_payment, name='pay'),
    path('<int:order_id>/plateste/succes/', views.payment_success, name='payment_success'),
]
