from django.urls import path
from .views import cart_detail, cart_add, cart_update, cart_remove

app_name = "cart"

urlpatterns = [
    path('', cart_detail, name='cart_detail'),
    path('add/<int:pizza_id>/', cart_add, name='cart_add'),
    path('update/<str:item_key>/', cart_update, name='cart_update'),
    path('remove/<str:item_key>/', cart_remove, name='cart_remove'),
]
