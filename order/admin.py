from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['pizza']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'status', 'paid', 'created_at')
    list_filter = ('status', 'paid', 'created_at')
    list_editable = ('status', 'paid')  
    search_fields = ('full_name', 'phone', 'address')
    inlines = [OrderItemInline]
