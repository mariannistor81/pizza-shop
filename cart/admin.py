from django.contrib import admin

from .models import CartSnapshot


@admin.register(CartSnapshot)
class CartSnapshotAdmin(admin.ModelAdmin):
    list_display = ('user', 'item_count', 'updated_at', 'reminder_sent_at')
    list_filter = ('reminder_sent_at',)
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('user', 'items', 'delivery_note', 'updated_at', 'reminder_sent_at')

    @admin.display(description='Produse')
    def item_count(self, obj):
        return sum(item.get('quantity', 0) for item in obj.items.values())
