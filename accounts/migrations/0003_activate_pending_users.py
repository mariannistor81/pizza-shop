from django.db import migrations


def activate_all(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    # Am renuntat la verificarea de email la inregistrare (link-ul de confirmare
    # nu ajungea intact prin email). Reactivam conturile ramase blocate din
    # perioada cat verificarea era activa.
    User.objects.filter(is_active=False).update(is_active=True)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_profile'),
    ]

    operations = [
        migrations.RunPython(activate_all, noop),
    ]
