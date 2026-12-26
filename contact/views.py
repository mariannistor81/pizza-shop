import logging
from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import render, redirect

from .forms import ContactForm
from .utils import ascii_safe

_logger = logging.getLogger(__name__)


def _get_owner_email():
    owner_email = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or getattr(settings, 'EMAIL_HOST_USER', '')
    if owner_email:
        return owner_email

    # Fara .env configurat, trimitem la adresa primului cont de superuser (contul de admin al magazinului).
    from django.contrib.auth.models import User
    superuser = User.objects.filter(is_superuser=True).exclude(email='').order_by('id').first()
    return superuser.email if superuser else ''


def _notify_owner(contact_message):
    owner_email = _get_owner_email()
    if not owner_email:
        _logger.warning("Contact notification skipped: no recipient configured.")
        return

    subject = ascii_safe(f'Mesaj nou de contact - {contact_message.subject or "Pizzashop"}')
    body = ascii_safe(
        f"Nume: {contact_message.name}\n"
        f"Email: {contact_message.email}\n"
        f"Subiect: {contact_message.subject}\n\n"
        f"{contact_message.message}"
    )

    email = EmailMessage(subject, body, None, [owner_email], reply_to=[contact_message.email])
    email.encoding = 'us-ascii'
    try:
        if email.send(fail_silently=False) != 1:
            _logger.warning("Contact notification was not delivered.")
    except Exception:
        _logger.warning("Contact notification failed.")


def contact_form(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            _notify_owner(contact_message)
            messages.success(request, 'Multumim! Mesajul tau a fost trimis, iti vom raspunde cat mai curand.')
            return redirect('contact:contact_form')
    else:
        form = ContactForm(initial={
            'name': request.user.get_full_name() or request.user.username if request.user.is_authenticated else '',
            'email': request.user.email if request.user.is_authenticated else '',
        })

    return render(request, 'contact/contact_form.html', {'form': form})
