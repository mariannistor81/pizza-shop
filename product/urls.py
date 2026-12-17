from django.urls import path
from . import views

app_name = 'product'

urlpatterns = [
    path('', views.pizza_list, name='pizza_list'),
    path('pizza/<int:pk>/', views.pizza_detail, name='pizza_detail'),
    path('pizza/<int:pk>/review/', views.add_review, name='add_review'),
    path('pizza/<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]