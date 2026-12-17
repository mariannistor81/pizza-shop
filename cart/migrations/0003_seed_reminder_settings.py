from django.conf import settings
from django.db import migrations


def seed_reminder_settings(apps, schema_editor):
    ReminderSettings = apps.get_model('cart', 'ReminderSettings')
    if ReminderSettings.objects.exists():
        return
    ReminderSettings.objects.create(
        pk=1,
        enabled=True,
        threshold_minutes=getattr(settings, 'CART_REMINDER_THRESHOLD_MINUTES', 60),
        check_interval_minutes=getattr(settings, 'CART_REMINDER_CHECK_INTERVAL_MINUTES', 15),
    )


def reverse_noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('cart', '0002_remindersettings'),
    ]

    operations = [
        migrations.RunPython(seed_reminder_settings, reverse_noop),
    ]
