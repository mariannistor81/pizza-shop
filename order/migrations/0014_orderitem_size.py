from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('order', '0013_orderitem_beverage_alter_orderitem_pizza'),
    ]

    operations = [
        migrations.AddField(
            model_name='orderitem',
            name='size',
            field=models.CharField(
                blank=True,
                choices=[('small', 'Small'), ('medium', 'Medium'), ('large', 'Large'), ('metru', 'La metru')],
                help_text='Marimea aleasa (doar pentru pizza; bauturile nu au marime).',
                max_length=10,
            ),
        ),
    ]
