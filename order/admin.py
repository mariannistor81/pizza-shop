from django.contrib import admin
from django import forms
from .models import Order, OrderItem, DiscountCode


@admin.register(DiscountCode)
class DiscountCodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_type', 'amount', 'active', 'valid_until')
    list_editable = ('active',)
    list_filter = ('discount_type', 'active')
    search_fields = ('code',)


def _checkout_locked(order):
    return bool(order and (
        order.stripe_checkout_session_id or order.stripe_checkout_attempt_id
        or (order.payment_method == Order.PaymentMethod.CARD_ONLINE and order.paid)
    ))


class OrderAdminForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = '__all__'

    def clean(self):
        data = super().clean()
        if data.get('payment_method') == Order.PaymentMethod.CARD_ONLINE and data.get('paid'):
            self.add_error('paid', 'Plata online se confirma numai prin Stripe.')
        return data


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['pizza', 'beverage']
    extra = 0

    def has_add_permission(self, request, obj=None):
        return not _checkout_locked(obj) and super().has_add_permission(request, obj)

    def has_change_permission(self, request, obj=None):
        return not _checkout_locked(obj) and super().has_change_permission(request, obj)

    def has_delete_permission(self, request, obj=None):
        return not _checkout_locked(obj) and super().has_delete_permission(request, obj)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): # regulile de editare si afisare.
    list_display = ('id', 'full_name', 'email', 'phone', 'order_total', 'discount_code', 'grand_total', 'delivery_method', 'payment_method', 'status', 'paid', 'created_at', 'daily_revenue') # coloanele din lista de comenzi
    list_filter = ('status', 'paid', 'delivery_method', 'payment_method', 'created_at') # adaug filtre la cautare
    list_editable = ('status',) # plata online nu se confirma manual din lista
    search_fields = ('full_name', 'email', 'phone', 'county', 'city', 'address') # cautare dupa criterii in lista de comenzi
    date_hierarchy = 'created_at' # permite navigarea rapida pe an/luna/zi
    inlines = [OrderItemInline] # afișează și permite gestionarea produselor (OrderItem) asociate fiecărei comenzi direct în pagina acesteia.
    form = OrderAdminForm
    readonly_fields = (
        'stripe_checkout_session_id', 'stripe_checkout_attempt_id',
        'stripe_checkout_attempt_started_at', 'stripe_checkout_amount',
    )

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj and (obj.payment_method == Order.PaymentMethod.CARD_ONLINE or _checkout_locked(obj)):
            fields.append('paid')
        if obj and (obj.paid or _checkout_locked(obj)):
            fields.append('payment_method')
        if _checkout_locked(obj):
            fields.extend(('discount_code', 'discount_amount', 'discount_percent'))
        return tuple(fields)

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
