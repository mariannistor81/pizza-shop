from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0026_alter_dish_price_help_text'),
    ]

    operations = [
        migrations.AddField(
            model_name='dishsize',
            name='available',
            field=models.BooleanField(
                default=True,
                help_text='Debifeaza daca aceasta pizza nu se face in aceasta marime (ex: nu se face La metru).',
            ),
        ),
    ]
