from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('order', '0015_order_stripe_checkout_session_id_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='order',
            name='email',
            field=models.EmailField(
                blank=True,
                help_text='Folosit pentru notificarile automate la schimbarea statusului comenzii.',
                max_length=254,
            ),
        ),
    ]
