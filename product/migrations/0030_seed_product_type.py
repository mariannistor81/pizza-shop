from django.db import migrations


def create_default_type(apps, schema_editor):
    ProductType = apps.get_model('product', 'ProductType')
    Category = apps.get_model('product', 'Category')

    pizza_type, _ = ProductType.objects.get_or_create(
        name='Pizza', defaults={'order': 0}
    )
    Category.objects.filter(product_type__isnull=True).update(product_type=pizza_type)


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0029_producttype_category_product_type'),
    ]

    operations = [
        migrations.RunPython(create_default_type, noop_reverse),
    ]
