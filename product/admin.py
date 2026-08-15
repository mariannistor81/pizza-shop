from django.contrib import admin
from .models import Beverage, Category, Dish, DishSize, Review, Section, Topping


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


@admin.register(Beverage)
class BeverageAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'available')
    list_editable = ('price', 'available')
    list_filter = ('available',)
    search_fields = ('name',)


class DishSizeInline(admin.TabularInline):
    model = DishSize
    fields = ('size', 'price', 'available')
    extra = 0
    max_num = 4
    can_delete = False


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'available', 'featured')
    list_filter = ('category', 'available', 'featured')
    search_fields = ('name', 'description')
    list_editable = ('available', 'price', 'featured')
    filter_horizontal = ('toppings',)
    inlines = [DishSizeInline]


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'placement', 'upper_title', 'subtitle', 'active', 'order')
    list_editable = ('active', 'order')
    list_display_links = ('title',)
    list_filter = ('placement', 'active')
    search_fields = ('title', 'upper_title', 'subtitle')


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
