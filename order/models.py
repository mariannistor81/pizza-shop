from django.db import models
from django.contrib.auth.models import User
from product.models import Dish, Topping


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

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    county = models.CharField(max_length=100, blank=True, verbose_name='Judet')
    city = models.CharField(max_length=100, blank=True, verbose_name='Localitate')
    address = models.CharField(max_length=250)
    delivery_method = models.CharField(max_length=20, choices=DeliveryMethod.choices, default=DeliveryMethod.LIVRARE)
    payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.NUMERAR)
    delivery_note = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PREGATIRE)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comanda #{self.id} - {self.full_name}"

    def get_total_price(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    pizza = models.ForeignKey(Dish, on_delete=models.SET_NULL, null=True, related_name='order_items')
    toppings = models.ManyToManyField(Topping, blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.pizza}"

    def get_cost(self):
        return self.price * self.quantity
