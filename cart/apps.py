import os
import sys

from django.apps import AppConfig
from django.conf import settings


class CartConfig(AppConfig):
    name = 'cart'

    def ready(self):
        # Allow isolated QA environments to disable the scheduler.
        if not getattr(
            settings,
            'CART_REMINDER_SCHEDULER_ENABLED',
            True,
        ):
            return

        # Pornim firul de fundal doar cand serverul
        # serveste cereri.
        if 'runserver' not in sys.argv:
            return

        # Evitam pornirea schedulerului in procesul watcher.
        if (
            os.environ.get('RUN_MAIN') != 'true'
            and '--noreload' not in sys.argv
        ):
            return

        from . import scheduler

        scheduler.start_background_reminder_thread()