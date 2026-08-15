from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Dish, DishSize, compute_default_size_price


@receiver(post_save, sender=Dish)
def create_default_sizes(sender, instance, created, **kwargs):
    """
    Orice pizza trebuie sa aiba toate cele 4 marimi standard (Small/Medium/Large/La metru).
    Daca o pizza e salvata fara nicio marime (ex: tocmai creata din admin), le generam automat,
    pornind de la pretul curent al pizzei ca reper pentru Medium. Preturile generate sunt doar
    valori implicite - pot fi ajustate oricand manual din admin, per pizza.
    """
    if instance.sizes.exists():
        return

    DishSize.objects.bulk_create([
        DishSize(
            dish=instance,
            size=size_code,
            price=compute_default_size_price(instance.price, size_code),
        )
        for size_code, _ in DishSize.SIZE_CHOICES
    ])
