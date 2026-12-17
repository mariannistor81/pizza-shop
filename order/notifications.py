"""
Notificare automata prin email catre client cand se schimba statusul unei comenzi
(din admin, Comenzi > Status). E "best effort": daca lipseste emailul de pe comanda
sau trimiterea esueaza, doar sarim peste - nu blocam niciodata salvarea in admin.
"""

from django.conf import settings
from django.core.mail import EmailMessage

_DIACRITICS_MAP = str.maketrans({
    'ă': 'a', 'Ă': 'A',
    'â': 'a', 'Â': 'A',
    'î': 'i', 'Î': 'I',
    'ș': 's', 'Ș': 'S',
    'ş': 's', 'Ş': 'S',
    'ț': 't', 'Ț': 'T',
    'ţ': 't', 'Ţ': 'T',
})


def _ascii_safe(text):
    text = (text or '').translate(_DIACRITICS_MAP)
    return text.encode('ascii', 'ignore').decode('ascii')


def send_status_email(order):
    """Trimite un email de confirmare la schimbarea statusului. Returneaza True/False."""
    if not order.email:
        return False

    status_label = _ascii_safe(order.get_status_display())
    subject = _ascii_safe(f'Comanda #{order.id} - status actualizat: {status_label}')
    body = _ascii_safe(
        f"Salut {order.full_name},\n\n"
        f"Comanda ta #{order.id} de pe Pizzashop are acum statusul: {status_label}.\n\n"
        "Poti urmari comanda oricand din contul tau sau din linkul primit la plasarea comenzii.\n\n"
        "Pizzashop"
    )

    from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or getattr(settings, 'EMAIL_HOST_USER', '') or None
    email = EmailMessage(subject, body, from_email, [order.email])
    email.encoding = 'us-ascii'
    try:
        email.send(fail_silently=False)
        return True
    except Exception:
        return False


def notify_status_change(order):
    """Trimite notificarea (best effort) pentru o comanda a carei stare tocmai s-a schimbat."""
    send_status_email(order)
