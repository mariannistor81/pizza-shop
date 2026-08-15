from decimal import Decimal, ROUND_HALF_UP

from django.db import migrations

SIZE_MULTIPLIERS = {
    'small': Decimal('0.8'),
    'medium': Decimal('1'),
    'large': Decimal('1.25'),
    'metru': Decimal('1.8'),
}
SIZE_CHOICES = ['small', 'medium', 'large', 'metru']


def compute_price(base_price, size):
    value = Decimal(base_price) * SIZE_MULTIPLIERS[size]
    return value.quantize(Decimal('1'), rounding=ROUND_HALF_UP)


def populate_sizes(apps, schema_editor):
    Dish = apps.get_model('product', 'Dish')
    DishSize = apps.get_model('product', 'DishSize')

    for dish in Dish.objects.all():
        if dish.sizes.exists():
            continue
        DishSize.objects.bulk_create([
            DishSize(dish=dish, size=size, price=compute_price(dish.price, size))
            for size in SIZE_CHOICES
        ])


def reverse_noop(apps, schema_editor):
    DishSize = apps.get_model('product', 'DishSize')
    DishSize.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0024_dishsize'),
    ]

    operations = [
        migrations.RunPython(populate_sizes, reverse_noop),
    ]
