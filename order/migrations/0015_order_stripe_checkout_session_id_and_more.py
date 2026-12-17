from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('order', '0014_orderitem_size'),
    ]

    operations = [
        migrations.AlterField(
            model_name='order',
            name='payment_method',
            field=models.CharField(
                choices=[
                    ('numerar', 'Numerar la livrare'),
                    ('card', 'Card la livrare'),
                    ('card_online', 'Card online (plata acum)'),
                ],
                default='numerar',
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name='order',
            name='stripe_checkout_session_id',
            field=models.CharField(
                blank=True,
                help_text='Completat automat cand se initiaza o plata online (Stripe) - nu se editeaza manual.',
                max_length=255,
            ),
        ),
    ]
