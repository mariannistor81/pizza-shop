from django.contrib.auth.models import Group, User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile

ADMINS_GROUP = 'Admins'
USERS_GROUP = 'Users'


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=User)
def sync_user_role_group(sender, instance, **kwargs):
    """
    Tine userul mereu in grupul corect:
    - Admins: is_staff sau is_superuser (adica Admin si Super Admin)
    - Users: toti ceilalti (userii normali, inclusiv cei inregistrati de pe site)
    """
    admins_group, _ = Group.objects.get_or_create(name=ADMINS_GROUP)
    users_group, _ = Group.objects.get_or_create(name=USERS_GROUP)

    if instance.is_staff or instance.is_superuser:
        instance.groups.add(admins_group)
        instance.groups.remove(users_group)
    else:
        instance.groups.add(users_group)
        instance.groups.remove(admins_group)
