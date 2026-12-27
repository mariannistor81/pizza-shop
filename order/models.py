from decimal import Decimal

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from product.models import Dish, DishSize, Topping


class DiscountCode(models.Model):
    class DiscountType(models.TextChoices):
        PROCENT = 'procent', 'Procent (%)'
        FIX = 'fix', 'Suma fixa (lei)'

    code = models.CharField(max_length=30, unique=True, help_text='Codul introdus de client (ex: PIZZA10)')
    discount_type = models.CharField(max_length=10, choices=DiscountType.choices, default=DiscountType.PROCENT)
    amount = models.DecimalField(
        max_digits=6, decimal_places=2,
        help_text='Procent (ex: 10 pentru 10%) sau suma fixa in lei, in functie de tip',
    )
    active = models.BooleanField(default=True)
    valid_until = models.DateTimeField(blank=True, null=True, help_text='Lasa gol daca nu vrei o data limita')

    class Meta:
        ordering = ['-id']
        verbose_name = 'Cod de reducere'
        verbose_name_plural = 'Coduri de reducere'

    def __str__(self):
        return self.code

    def save(self, *args, **kwargs):
        self.code = (self.code or '').strip().upper()
        super().save(*args, **kwargs)

    def is_valid(self):
        if not self.active:
            return False
        if self.valid_until and timezone.now() > self.valid_until:
            return False
        return True

    def compute_discount(self, subtotal):
        subtotal = Decimal(subtotal)
        if self.discount_type == self.DiscountType.PROCENT:
            value = (subtotal * self.amount) / Decimal('100')
        else:
            value = self.amount
        value = value.quantize(Decimal('0.01'))
        return min(value, subtotal)


class Order(models.Model):
    class Status(models.TextChoices):
        PREGATIRE = 'pregatire', 'In pregatire'
        DRUM = 'drum', 'Pe drum'
        LIVRATA = 'livrata', 'Livrata'

    class DeliveryMethod(models.TextChoices):
        LIVRARE = 'livrare', 'Livrare la adresa'
        RIDICARE = 'ridicare', 'Ridicare din local'

    class PaymentMethod(models.TextChoices):
        NUMERAR = 'numerar', 'Numerar la livrare'
        CARD = 'card', 'Card la livrare'
        CARD_ONLINE = 'card_online', 'Card online (plata acum)'

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    full_name = models.CharField(max_length=150)
    email = models.EmailField(
        blank=True,
        help_text='Folosit pentru notificarile automate la schimbarea statusului comenzii.',
    )
    phone = models.CharField(max_length=30)
    county = models.CharField(max_length=100, blank=True, verbose_name='Judet')
    city = models.CharField(max_length=100, blank=True, verbose_name='Localitate')
    address = models.CharField(max_length=250)
    delivery_method = models.CharField(max_length=20, choices=DeliveryMethod.choices, default=DeliveryMethod.LIVRARE)
    payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.NUMERAR)
    delivery_note = models.CharField(max_length=300, blank=True)
    discount_code = models.CharField(max_length=30, blank=True)
    discount_amount = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    discount_percent = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True,
        help_text='Completat doar daca reducerea a fost de tip procent',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PREGATIRE)
    stripe_checkout_session_id = models.CharField(
        max_length=255, blank=True,
        help_text='Completat automat cand se initiaza o plata online (Stripe) - nu se editeaza manual.',
    )

    stripe_checkout_attempt_id = models.UUIDField(null=True, blank=True, editable=False, unique=True)
    stripe_checkout_attempt_started_at = models.DateTimeField(null=True, blank=True, editable=False)
    stripe_checkout_amount = models.PositiveIntegerField(null=True, blank=True, editable=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comanda #{self.id} - {self.full_name}"

    def get_total_price(self):
        return sum(item.get_cost() for item in self.items.all())

    def get_grand_total(self):
        total = self.get_total_price() - self.discount_amount
        return total if total > 0 else Decimal('0')


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    pizza = models.ForeignKey(Dish, on_delete=models.SET_NULL, null=True, blank=True, related_name='order_items')
    beverage = models.ForeignKey(
        'product.Beverage', on_delete=models.SET_NULL, null=True, blank=True, related_name='order_items',
    )
    toppings = models.ManyToManyField(Topping, blank=True)
    size = models.CharField(
        max_length=10, choices=DishSize.SIZE_CHOICES, blank=True,
        help_text="Marimea aleasa (doar pentru pizza; bauturile nu au marime).",
    )
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"

    @property
    def product_name(self):
        if self.pizza:
            return str(self.pizza)
        if self.beverage:
            return str(self.beverage)
        return 'produs sters'

    def get_cost(self):
        return self.price * self.quantity
