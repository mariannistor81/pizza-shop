# Generated manually

from django.db import migrations

ADMINS_GROUP = 'Admins'
USERS_GROUP = 'Users'


OLD_GROUPS_TO_REMOVE = ['admin', 'super_admin']


def create_groups_and_backfill(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    User = apps.get_model('auth', 'User')

    # Grupuri vechi, create manual inainte, inlocuite acum de Admins/Users.
    Group.objects.filter(name__in=OLD_GROUPS_TO_REMOVE).delete()

    admins_group, _ = Group.objects.get_or_create(name=ADMINS_GROUP)
    users_group, _ = Group.objects.get_or_create(name=USERS_GROUP)

    for user in User.objects.all():
        if user.is_staff or user.is_superuser:
            user.groups.add(admins_group)
            user.groups.remove(users_group)
        else:
            user.groups.add(users_group)
            user.groups.remove(admins_group)


def remove_groups(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name__in=[ADMINS_GROUP, USERS_GROUP]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.RunPython(create_groups_and_backfill, remove_groups),
    ]
