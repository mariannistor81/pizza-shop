from django.core.management.base import BaseCommand

from cart.reminders import send_abandoned_cart_reminders


class Command(BaseCommand):
    help = 'Trimite email de memento pentru cosurile abandonate (produse lasate in cos, comanda nefinalizata).'

    def add_arguments(self, parser):
        parser.add_argument(
            '--minutes', type=int, default=None,
            help='Peste cate minute de inactivitate se considera cosul abandonat '
                 '(implicit: valoarea din admin, Cos > Setari memento cos abandonat).',
        )

    def handle(self, *args, **options):
        sent = send_abandoned_cart_reminders(threshold_minutes=options.get('minutes'))
        self.stdout.write(self.style.SUCCESS(f'Trimise {sent} memento-uri de cos abandonat.'))
