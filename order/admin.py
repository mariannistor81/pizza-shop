from django.contrib import admin
from .models import Order, OrderItem, DiscountCode


@admin.register(DiscountCode)
class DiscountCodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_type', 'amount', 'active', 'valid_until')
    list_editable = ('active',)
    list_filter = ('discount_type', 'active')
    search_fields = ('code',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['pizza', 'beverage']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): # regulile de editare si afisare.
    list_display = ('id', 'full_name', 'email', 'phone', 'order_total', 'discount_code', 'grand_total', 'delivery_method', 'payment_method', 'status', 'paid', 'created_at', 'daily_revenue') # coloanele din lista de comenzi
    list_filter = ('status', 'paid', 'delivery_method', 'payment_method', 'created_at') # adaug filtre la cautare
    list_editable = ('status', 'paid') #permite midiuficarea campurilor respective (ex: status si paid)
    search_fields = ('full_name', 'email', 'phone', 'county', 'city', 'address') # cautare dupa criterii in lista de comenzi
    date_hierarchy = 'created_at' # permite navigarea rapida pe an/luna/zi
    inlines = [OrderItemInline] # afișează și permite gestionarea produselor (OrderItem) asociate fiecărei comenzi direct în pagina acesteia.
    readonly_fields = ('stripe_checkout_session_id',) # completat automat de Stripe, doar pentru diagnostic

    @admin.display(description='Total Order')
    def order_total(self, obj):
        return f"{obj.get_total_price():.2f} lei"

    @admin.display(description='Total cu reducere')
    def grand_total(self, obj):
        return f"{obj.get_grand_total():.2f} lei"

    @admin.display(description='Daily income')
    def daily_revenue(self, obj):
        day = obj.created_at.date()
        orders_that_day = Order.objects.filter(created_at__date=day)
        total = sum(o.get_total_price() for o in orders_that_day)
        return f"{total:.2f} lei"
