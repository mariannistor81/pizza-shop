from django.urls import path
from .views import (
    cart_detail, cart_add, cart_update, cart_remove, cart_set_delivery_note,
    cart_apply_discount, cart_remove_discount,
)

app_name = "cart"

urlpatterns = [
    path('', cart_detail, name='cart_detail'),
    path('add/<int:pizza_id>/', cart_add, name='cart_add'),
    path('update/<str:item_key>/', cart_update, name='cart_update'),
    path('note/', cart_set_delivery_note, name='cart_set_delivery_note'),
    path('remove/<str:item_key>/', cart_remove, name='cart_remove'),
    path('discount/apply/', cart_apply_discount, name='cart_apply_discount'),
    path('discount/remove/', cart_remove_discount, name='cart_remove_discount'),
]
