from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['pizza']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): # regulile de editare si afisare.
    list_display = ('id', 'full_name', 'phone', 'delivery_method', 'payment_method', 'status', 'paid', 'created_at') # coloanele din lista de comenzi
    list_filter = ('status', 'paid', 'delivery_method', 'payment_method', 'created_at') # adaug filtre la cautare
    list_editable = ('status', 'paid') #permite midiuficarea campurilor respective (ex: status si paid)
    search_fields = ('full_name', 'phone', 'county', 'city', 'address') # cautare dupa criterii in lista de comenzi
    inlines = [OrderItemInline] # afișează și permite gestionarea produselor (OrderItem) asociate fiecărei comenzi direct în pagina acesteia.
