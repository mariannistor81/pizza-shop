from django.contrib import admin
from .models import Category, Dish, Review, Topping


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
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


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('pizza', 'user', 'rating', 'created_at')
    list_filter = ('rating',)
    readonly_fields = ('created_at',)
