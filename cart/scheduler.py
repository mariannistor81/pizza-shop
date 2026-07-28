import threading
import time

from django.conf import settings

_started = False
_lock = threading.Lock()


def _loop():
    from django.db import close_old_connections
    from .reminders import send_abandoned_cart_reminders

    interval_seconds = max(60, getattr(settings, 'CART_REMINDER_CHECK_INTERVAL_MINUTES', 15) * 60)

    while True:
        try:
            send_abandoned_cart_reminders()
        except Exception:
            # Nu lasam firul de fundal sa crape serverul daca trimiterea unui email esueaza.
            pass
        finally:
            close_old_connections()
        time.sleep(interval_seconds)


def start_background_reminder_thread():
    """
    Porneste firul de fundal o singura data, care verifica periodic cosurile
    abandonate cat timp "python manage.py runserver" ruleaza. Daca opresti
    serverul, verificarea se opreste si ea (nu e un job persistent la nivel de
    sistem de operare) - pentru asta ai nevoie de un cron/Task Scheduler care sa
    ruleze periodic "python manage.py send_abandoned_cart_reminders".
    """
    global _started
    with _lock:
        if _started:
            return
        _started = True

    thread = threading.Thread(target=_loop, daemon=True, name='cart-reminder-scheduler')
    thread.start()
