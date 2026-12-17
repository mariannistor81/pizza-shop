from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Beverage, Category, Dish, DishSize, Favorite, ProductType, Review, Section, Topping


@admin.register(ProductType)
class ProductTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'has_sizes')
    list_editable = ('order', 'has_sizes')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_type', 'order')
    list_editable = ('order',)
    list_filter = ('product_type',)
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
    list_display = ('name', 'category', 'product_type', 'price', 'available', 'featured')
    list_filter = ('category', 'available', 'featured')
    search_fields = ('name', 'description')
    list_editable = ('available', 'price', 'featured')
    filter_horizontal = ('toppings',)
    inlines = [DishSizeInline]
    change_list_template = 'admin/product/dish/change_list.html'

    # Filtrul de "Tip produs" (Pizza/Burgeri/...) e afisat ca dropdown langa cautare
    # (vezi templates/admin/product/dish/change_list.html), nu ca sertar de filtre
    # standard - de-aia nu e in list_filter. lookup_allowed permite explicit acest
    # parametru din URL, altfel Django l-ar respinge ca "lookup nepermis".
    PRODUCT_TYPE_LOOKUP = 'category__product_type__id__exact'

    def lookup_allowed(self, lookup, value, request=None):
        if lookup == self.PRODUCT_TYPE_LOOKUP:
            return True
        return super().lookup_allowed(lookup, value, request)

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['product_types'] = ProductType.objects.order_by('order', 'name')
        extra_context['current_product_type_id'] = request.GET.get(self.PRODUCT_TYPE_LOOKUP, '')
        return super().changelist_view(request, extra_context=extra_context)

    @admin.display(description='Tip produs', ordering='category__product_type')
    def product_type(self, obj):
        product_type = obj.category.product_type
        url = reverse('admin:product_dish_changelist') + f'?{self.PRODUCT_TYPE_LOOKUP}={product_type.id}'
        return format_html('<a href="{}">{}</a>', url, product_type.name)


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'placement', 'upper_title', 'subtitle', 'active', 'order')
    list_editable = ('active', 'order')
    list_display_links = ('title',)
    list_filter = ('placement', 'active')
    search_fields = ('title', 'upper_title', 'subtitle')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'pizza', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'user__email', 'pizza__name')
    readonly_fields = ('created_at',)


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
