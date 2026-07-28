import os
import sys

from django.apps import AppConfig


class CartConfig(AppConfig):
    name = 'cart'

    def ready(self):
        # Pornim firul de fundal doar cand serverul chiar serveste cereri (runserver),
        # nu la fiecare "manage.py migrate"/"makemigrations"/"shell" etc.
        if 'runserver' not in sys.argv:
            return

        # Cu auto-reload activ, Django porneste un proces "watcher" si un proces
        # copil (cel care chiar serveste). RUN_MAIN='true' e setat doar in copil.
        # Cu --noreload exista un singur proces, deci RUN_MAIN nu mai e setat.
        if os.environ.get('RUN_MAIN') != 'true' and '--noreload' not in sys.argv:
            return

        from . import scheduler
        scheduler.start_background_reminder_thread()
