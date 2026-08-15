import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('product', '0023_beverage'),
    ]

    operations = [
        migrations.CreateModel(
            name='DishSize',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('size', models.CharField(choices=[('small', 'Small'), ('medium', 'Medium'), ('large', 'Large'), ('metru', 'La metru')], max_length=10)),
                ('price', models.DecimalField(decimal_places=2, max_digits=6)),
                ('dish', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sizes', to='product.dish')),
            ],
            options={
                'verbose_name': 'Marime pizza',
                'verbose_name_plural': 'Marimi pizza',
                'unique_together': {('dish', 'size')},
            },
        ),
    ]
