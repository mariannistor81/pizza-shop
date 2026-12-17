from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import Order
from .notifications import notify_status_change


@receiver(pre_save, sender=Order)
def _capture_old_status(sender, instance, **kwargs):
    """
    Retine statusul dinaintea salvarii, ca sa putem compara in post_save si sa
    trimitem notificare doar cand statusul chiar s-a schimbat (nu la orice
    salvare a comenzii - ex: cand se bifeaza doar 'paid').
    """
    if instance.pk:
        try:
            instance._old_status = Order.objects.get(pk=instance.pk).status
        except Order.DoesNotExist:
            instance._old_status = None
    else:
        instance._old_status = None


@receiver(post_save, sender=Order)
def _notify_on_status_change(sender, instance, created, **kwargs):
    if created:
        return  # nu trimitem notificare la plasarea comenzii, doar la schimbarea statusului

    old_status = getattr(instance, '_old_status', None)
    if old_status is not None and old_status != instance.status:
        notify_status_change(instance)
