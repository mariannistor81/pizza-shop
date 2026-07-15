from django.contrib import admin
from .models import Category, Dish, HeroMessage, Review, Topping


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)
    search_fields = ('name',)


@admin.register(Topping)
class ToppingAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'available')
    list_editable = ('price', 'available')
    list_filter = ('available',)
    search_fields = ('name',)


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'available', 'featured')
    list_filter = ('category', 'available', 'featured')
    search_fields = ('name', 'description')
    list_editable = ('available', 'price', 'featured')
    filter_horizontal = ('toppings',)


@admin.register(HeroMessage)
class HeroMessageAdmin(admin.ModelAdmin):
    list_display = ('text', 'active', 'order')
    list_editable = ('active', 'order')
    list_filter = ('active',)
    search_fields = ('text',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('pizza', 'display_name', 'rating', 'approved', 'created_at')
    list_filter = ('approved', 'rating')
    list_editable = ('approved',)
    search_fields = ('guest_name', 'comment', 'pizza__name')
    readonly_fields = ('created_at',)
    actions = ['approve_reviews', 'unapprove_reviews']

    @admin.action(description='Aproba recenziile selectate')
    def approve_reviews(self, request, queryset):
        queryset.update(approved=True)

    @admin.action(description='Retrage aprobarea recenziilor selectate')
    def unapprove_reviews(self, request, queryset):
        queryset.update(approved=False)
