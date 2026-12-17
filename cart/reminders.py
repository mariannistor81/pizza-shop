from datetime import timedelta

from django.conf import settings
from django.core.mail import EmailMessage
from django.utils import timezone

from product.models import Dish

from .models import CartSnapshot, ReminderSettings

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


def send_abandoned_cart_reminders(threshold_minutes=None):
    """
    Trimite email userilor autentificati care au produse in cos de cel putin
    `threshold_minutes` minute si nu au primit deja un memento pentru acest cos
    (reminder_sent_at se reseteaza automat de fiecare data cand userul mai
    modifica cosul, deci primeste memento din nou daca ramane iar inactiv).
    Fara argument explicit, foloseste setarile din admin (Cos > Setari memento cos
    abandonat). Returneaza numarul de emailuri trimise cu succes.
    """
    reminder_settings = ReminderSettings.get_solo()
    if threshold_minutes is None and not reminder_settings.enabled:
        return 0

    minutes = threshold_minutes if threshold_minutes is not None else reminder_settings.threshold_minutes
    cutoff = timezone.now() - timedelta(minutes=minutes)

    snapshots = CartSnapshot.objects.filter(
        updated_at__lte=cutoff, reminder_sent_at__isnull=True,
    ).select_related('user')

    sent = 0
    for snapshot in snapshots:
        if not snapshot.user.email:
            continue
        if _send_reminder_email(snapshot):
            snapshot.reminder_sent_at = timezone.now()
            snapshot.save(update_fields=['reminder_sent_at'])
            sent += 1
    return sent


def _send_reminder_email(snapshot):
    pizza_ids = [item['pizza_id'] for item in snapshot.items.values()]
    pizzas_by_id = {p.id: p for p in Dish.objects.filter(id__in=pizza_ids)}

    lines = []
    for item in snapshot.items.values():
        pizza = pizzas_by_id.get(item['pizza_id'])
        if not pizza:
            continue
        lines.append(f"- {pizza.name} x{item['quantity']}")

    if not lines:
        return False

    user_name = snapshot.user.first_name or snapshot.user.username
    body = _ascii_safe(
        f"Salut {user_name},\n\n"
        "Ai lasat cateva produse in cosul tau de pe Pizzashop si comanda nu a fost finalizata inca:\n\n"
        + "\n".join(lines) +
        "\n\nIntra pe site si finalizeaza comanda cat mai sunt calde :)\n\n"
        "Pizzashop"
    )
    subject = _ascii_safe('Ai uitat ceva in cosul de pe Pizzashop')

    from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or getattr(settings, 'EMAIL_HOST_USER', '') or None
    email = EmailMessage(subject, body, from_email, [snapshot.user.email])
    email.encoding = 'us-ascii'
    try:
        email.send(fail_silently=False)
        return True
    except Exception:
        return False
