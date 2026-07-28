from django.conf import settings
from django.db import models


class CartSnapshot(models.Model):
    """
    Oglindeste continutul cosului (care traieste normal doar in sesiune) pentru
    userii autentificati, ca sa putem detecta 'cosuri abandonate' si trimite
    memento chiar si atunci cand nu exista o cerere HTTP activa (job periodic).
    """
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart_snapshot')
    items = models.JSONField(default=dict, blank=True)
    delivery_note = models.CharField(max_length=300, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Cos abandonat'
        verbose_name_plural = 'Cosuri abandonate'

    def __str__(self):
        return f"Cos {self.user.username} ({len(self.items)} produse)"
