from django.conf import settings
from django.db import models


class ReminderSettings(models.Model):
    """
    Setari pentru memento-ul de cos abandonat, editabile direct din admin (fara sa
    fie nevoie sa modifici .env si sa repornesti serverul). E un singleton - exista
    mereu un singur rand in aceasta tabela (vezi get_solo()).
    """
    enabled = models.BooleanField(
        default=True,
        help_text="Debifeaza ca sa oprești complet trimiterea automata de memento-uri.",
    )
    threshold_minutes = models.PositiveIntegerField(
        default=60,
        help_text="Peste cate minute de inactivitate (cosul nemodificat) se considera un cos abandonat "
                   "si se trimite email de memento.",
    )
    check_interval_minutes = models.PositiveIntegerField(
        default=15,
        help_text="La ce interval verifica firul de fundal cosurile abandonate, cat timp ruleaza "
                   "\"python manage.py runserver\". O schimbare aici se aplica la urmatoarea verificare, "
                   "fara sa fie nevoie sa repornesti serverul.",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Setari memento cos abandonat'
        verbose_name_plural = 'Setari memento cos abandonat'

    def __str__(self):
        return 'Setari memento cos abandonat'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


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
