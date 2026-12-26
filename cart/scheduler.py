import logging
import threading
import time

_logger = logging.getLogger(__name__)

_started = False
_lock = threading.Lock()


def _loop():
    from django.db import close_old_connections
    from .models import ReminderSettings
    from .reminders import send_abandoned_cart_reminders

    while True:
        try:
            send_abandoned_cart_reminders()
        except Exception:
            # Nu lasam firul de fundal sa crape serverul daca trimiterea unui email esueaza.
            _logger.warning("Abandoned cart reminder processing failed.")

        # Citim intervalul la fiecare iteratie (nu o singura data la pornire), ca o
        # schimbare facuta in admin (Cos > Setari memento cos abandonat) sa se aplice
        # de la urmatoarea verificare, fara sa fie nevoie sa repornesti serverul.
        try:
            interval_minutes = ReminderSettings.get_solo().check_interval_minutes
        except Exception:
            _logger.warning("Reminder interval unavailable; using fallback.")
            interval_minutes = 15
        finally:
            close_old_connections()

        time.sleep(max(60, interval_minutes * 60))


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
