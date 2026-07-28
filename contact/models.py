from django.db import models


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name='Nume')
    email = models.EmailField(verbose_name='Email')
    subject = models.CharField(max_length=200, blank=True, verbose_name='Subiect')
    message = models.TextField(verbose_name='Mesaj')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False, help_text='Bifeaza dupa ce ai raspuns clientului')
    reply_text = models.TextField(blank=True, verbose_name='Raspuns trimis')
    replied_at = models.DateTimeField(null=True, blank=True, verbose_name='Data raspunsului')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Mesaj de contact'
        verbose_name_plural = 'Mesaje de contact'

    def __str__(self):
        return f"{self.name} - {self.subject or 'fara subiect'}"
