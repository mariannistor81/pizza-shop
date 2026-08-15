from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0025_populate_dish_sizes'),
    ]

    operations = [
        migrations.AlterField(
            model_name='dish',
            name='price',
            field=models.DecimalField(
                decimal_places=2,
                max_digits=6,
                help_text="Pret de referinta (folosit ca baza pentru marimea Medium cand se genereaza automat preturile pe marimi). Odata generate, preturile reale pe marimi se editeaza mai jos, in sectiunea Marimi pizza.",
            ),
        ),
    ]
