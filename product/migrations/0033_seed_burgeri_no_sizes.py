from django.db import migrations


def turn_off_sizes_for_burgeri(apps, schema_editor):
    ProductType = apps.get_model('product', 'ProductType')
    ProductType.objects.filter(name='Burgeri').update(has_sizes=False)


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0032_producttype_has_sizes'),
    ]

    operations = [
        migrations.RunPython(turn_off_sizes_for_burgeri, noop_reverse),
    ]
