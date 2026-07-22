from django.conf import settings
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=30, blank=True, verbose_name='Telefon')
    county = models.CharField(max_length=100, blank=True, verbose_name='Judet')
    city = models.CharField(max_length=100, blank=True, verbose_name='Localitate')
    address = models.CharField(max_length=250, blank=True, verbose_name='Adresa')

    def __str__(self):
        return f"Profil {self.user.username}"
