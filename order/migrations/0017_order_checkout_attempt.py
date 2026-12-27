from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('order', '0016_order_email')]

    operations = [
        migrations.AddField(
            model_name='order',
            name='stripe_checkout_attempt_id',
            field=models.UUIDField(blank=True, editable=False, null=True, unique=True),
        ),
        migrations.AddField(
            model_name='order',
            name='stripe_checkout_attempt_started_at',
            field=models.DateTimeField(blank=True, editable=False, null=True),
        ),
        migrations.AddField(
            model_name='order',
            name='stripe_checkout_amount',
            field=models.PositiveIntegerField(blank=True, editable=False, null=True),
        ),
    ]
