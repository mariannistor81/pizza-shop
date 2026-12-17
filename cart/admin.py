from django.contrib import admin
from django.shortcuts import redirect
from django.utils.html import format_html, format_html_join

from product.models import Beverage, Dish, Topping
from .models import CartSnapshot, ReminderSettings


@admin.register(ReminderSettings)
class ReminderSettingsAdmin(admin.ModelAdmin):
    """
    Singleton: exista mereu un singur rand, deci nu are sens sa aratam o lista sau
    optiunea de "adauga" alt rand - trimitem direct la formularul de editare.
    """
    fields = ('enabled', 'threshold_minutes', 'check_interval_minutes', 'updated_at')
    readonly_fields = ('updated_at',)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = ReminderSettings.get_solo()
        return redirect('admin:cart_remindersettings_change', obj.pk)


@admin.register(CartSnapshot)
class CartSnapshotAdmin(admin.ModelAdmin):
    list_display = ('user', 'item_count', 'updated_at', 'reminder_sent_at')
    list_filter = ('reminder_sent_at',)
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('user', 'items_display', 'delivery_note', 'updated_at', 'reminder_sent_at')
    fields = ('user', 'items_display', 'delivery_note', 'updated_at', 'reminder_sent_at')

    @admin.display(description='Produse')
    def item_count(self, obj):
        return sum(item.get('quantity', 0) for item in obj.items.values())

    @admin.display(description='Produse in cos')
    def items_display(self, obj):
        items = obj.items.values()

        dish_ids = {item['pizza_id'] for item in items if item.get('kind', 'dish') == 'dish'}
        beverage_ids = {item['beverage_id'] for item in items if item.get('kind') == 'beverage'}
        topping_ids = {tid for item in items for tid in item.get('topping_ids', [])}

        dishes = {d.id: d for d in Dish.objects.filter(id__in=dish_ids)}
        beverages = {b.id: b for b in Beverage.objects.filter(id__in=beverage_ids)}
        toppings = {t.id: t for t in Topping.objects.filter(id__in=topping_ids)}

        lines = []
        for item in items:
            quantity = item.get('quantity', 0)
            unit_price = item.get('unit_price', '0')

            if item.get('kind') == 'beverage':
                beverage = beverages.get(item.get('beverage_id'))
                name = beverage.name if beverage else 'Bautura stearsa'
                lines.append(f"{quantity} x {name} - {unit_price} lei/buc")
            else:
                dish = dishes.get(item.get('pizza_id'))
                name = dish.name if dish else 'Produs sters'
                topping_names = [
                    toppings[tid].name for tid in item.get('topping_ids', []) if tid in toppings
                ]
                extra = f" (+ {', '.join(topping_names)})" if topping_names else ''
                lines.append(f"{quantity} x {name}{extra} - {unit_price} lei/buc")

        if not lines:
            return '(cos gol)'

        return format_html(
            '<ul style="margin:0;padding-left:1.2rem;">{}</ul>',
            format_html_join('', '<li>{}</li>', ((line,) for line in lines)),
        )
