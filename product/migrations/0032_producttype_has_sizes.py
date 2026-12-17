from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0031_alter_category_product_type_notnull'),
    ]

    operations = [
        migrations.AddField(
            model_name='producttype',
            name='has_sizes',
            field=models.BooleanField(
                default=True,
                help_text='Bifat: produsele din acest tip au marimi (Small/Medium/Large/La metru), ca la pizza. Debifat: fiecare produs are un singur pret, fara alegere de marime (ex: burgeri).',
            ),
        ),
    ]
