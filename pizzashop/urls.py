from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('meniu/', include('product.urls')),   # → pizza_list, pizza_detail
    path('cart/', include('cart.urls')),        # → cart_detail, cart_add...
    path('order/', include('order.urls')),      # → order_create
    path('cont/', include('accounts.urls')),    # → register, login, logout, profile
    path('accounts/', include('allauth.urls')), # → login social Google/Facebook (allauth)
    path('contact/', include('contact.urls')),  # → formular de contact
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
