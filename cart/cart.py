from decimal import Decimal
from product.models import Beverage, Dish, DishSize, Topping

CART_SESSION_ID = 'cart'
CART_NOTE_SESSION_ID = 'cart_delivery_note'
CART_DISCOUNT_SESSION_ID = 'cart_discount_code'

DEFAULT_SIZE = DishSize.MEDIUM
SIZE_LABELS = dict(DishSize.SIZE_CHOICES)


def make_item_key(pizza_id, size, topping_ids):
    """
    Fiecare combinatie unica de (pizza, marime, toppinguri alese) e o linie separata in cos,
    ca sa poti comanda aceeasi pizza de mai multe ori, cu marimi/toppinguri diferite.
    """
    sorted_ids = sorted(int(t) for t in topping_ids)
    suffix = '-'.join(str(t) for t in sorted_ids)
    return f"{pizza_id}_{size}_{suffix}"


class Cart:
    """
    Cos de cumparaturi salvat in sesiunea utilizatorului.
    Structura in sesiune:
    {
      '<item_key>': {
          'pizza_id': int,
          'topping_ids': [int, ...],
          'quantity': int,
          'unit_price': '12.50',
      },
      ...
    }
    Mentiunile finale de livrare (pentru toata comanda, nu per produs) se tin separat,
    sub cheia CART_NOTE_SESSION_ID.
    """

    def __init__(self, request):
        self.session = request.session
        self.user = getattr(request, 'user', None)
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart = cart

    def save(self):
        self.session.modified = True
        self._sync_snapshot()

    def _sync_snapshot(self):
        """Oglindeste cosul in DB pentru userii autentificati, ca sa putem detecta cosuri abandonate."""
        if not self.user or not getattr(self.user, 'is_authenticated', False):
            return

        from .models import CartSnapshot

        if self.cart:
            CartSnapshot.objects.update_or_create(
                user=self.user,
                defaults={
                    'items': self.cart,
                    'delivery_note': self.get_delivery_note(),
                    'reminder_sent_at': None,
                },
            )
        else:
            CartSnapshot.objects.filter(user=self.user).delete()

    def add(self, pizza, size=None, topping_ids=None, quantity=1, update_quantity=False):
        topping_ids = topping_ids or []
        toppings = Topping.objects.filter(id__in=topping_ids, dishes=pizza, available=True)

        # Marimea trebuie sa fie una valida SI disponibila pentru aceasta pizza (unele marimi
        # pot fi dezactivate din admin, ex: o pizza care nu se face La metru). Daca marimea
        # trimisa nu e valabila, cadem pe marimea implicita a pizzei (Medium, sau prima disponibila).
        size_obj = next((s for s in pizza.sizes.all() if s.size == size and s.available), None)
        if size_obj is None:
            fallback_code = pizza.default_size_code
            size_obj = next((s for s in pizza.sizes.all() if s.size == fallback_code), None)
        size = size_obj.size if size_obj else DEFAULT_SIZE

        # Produsele cu o singura marime (ex: burgeri) nu retin marimea in cos/comanda -
        # clientul n-a ales nicio marime, deci nu are sens sa apara "Marime: Medium" pe undeva.
        if not pizza.has_multiple_sizes:
            size = ''

        base_price = size_obj.price if size_obj else pizza.price
        unit_price = base_price + sum((t.price for t in toppings), Decimal('0'))

        key = make_item_key(pizza.id, size, [t.id for t in toppings])

        if key not in self.cart:
            self.cart[key] = {
                'kind': 'dish',
                'pizza_id': pizza.id,
                'size': size,
                'topping_ids': [t.id for t in toppings],
                'quantity': 0,
                'unit_price': str(unit_price),
            }

        if update_quantity:
            self.cart[key]['quantity'] = quantity
        else:
            self.cart[key]['quantity'] += quantity

        if self.cart[key]['quantity'] <= 0:
            self.remove(key)
        else:
            self.save()

        return key

    def add_beverage(self, beverage, quantity=1, update_quantity=False):
        """
        Bautura e un produs separat de Dish (fara categorie/toppinguri) - are propria
        linie in cos, identificata printr-o cheie distincta (bev_<id>).
        """
        key = f"bev_{beverage.id}"

        if key not in self.cart:
            self.cart[key] = {
                'kind': 'beverage',
                'beverage_id': beverage.id,
                'quantity': 0,
                'unit_price': str(beverage.price),
            }

        if update_quantity:
            self.cart[key]['quantity'] = quantity
        else:
            self.cart[key]['quantity'] += quantity

        if self.cart[key]['quantity'] <= 0:
            self.remove(key)
        else:
            self.save()

        return key

    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            if not self.cart:
                self.session[CART_DISCOUNT_SESSION_ID] = ''
            self.save()

    def clear(self):
        self.cart = {}
        self.session[CART_SESSION_ID] = {}
        self.session[CART_NOTE_SESSION_ID] = ''
        self.session[CART_DISCOUNT_SESSION_ID] = ''
        self.save()

    def get_delivery_note(self):
        return self.session.get(CART_NOTE_SESSION_ID, '')

    def set_delivery_note(self, note):
        self.session[CART_NOTE_SESSION_ID] = note.strip()[:300]
        self.save()

    def get_discount_code(self):
        return self.session.get(CART_DISCOUNT_SESSION_ID, '')

    def remove_discount_code(self):
        """Remove the discount without changing cart items or notes."""
        self.session[CART_DISCOUNT_SESSION_ID] = ''
        self.save()

    def apply_discount_code(self, code):
        from order.models import DiscountCode

        if not self.cart:
            return False, 'Cosul este gol.'

        code = (code or '').strip().upper()
        if not code:
            return False, 'Introdu un cod de reducere.'

        try:
            discount = DiscountCode.objects.get(code=code)
        except DiscountCode.DoesNotExist:
            return False, 'Codul introdus nu exista.'

        if not discount.is_valid():
            return False, 'Codul nu mai este valabil.'

        self.session[CART_DISCOUNT_SESSION_ID] = code
        self.save()
        return True, f'Codul "{code}" a fost aplicat.'

    def get_discount(self):
        """Returns (DiscountCode|None, Decimal amount) pentru codul aplicat curent, daca mai e valid."""
        from order.models import DiscountCode

        code = self.get_discount_code()
        if not code:
            return None, Decimal('0')

        try:
            discount = DiscountCode.objects.get(code=code)
        except DiscountCode.DoesNotExist:
            return None, Decimal('0')

        if not discount.is_valid():
            return None, Decimal('0')

        return discount, discount.compute_discount(self.get_total_price())

    def get_final_total(self):
        total = self.get_total_price() - self.get_discount()[1]
        return total if total > 0 else Decimal('0')

    def __iter__(self):
        pizza_ids = {
            item['pizza_id'] for item in self.cart.values()
            if item.get('kind', 'dish') == 'dish'
        }
        pizzas_by_id = {p.id: p for p in Dish.objects.filter(id__in=pizza_ids)}

        beverage_ids = {
            item['beverage_id'] for item in self.cart.values()
            if item.get('kind') == 'beverage'
        }
        beverages_by_id = {b.id: b for b in Beverage.objects.filter(id__in=beverage_ids)}

        all_topping_ids = {
            tid for item in self.cart.values() for tid in item.get('topping_ids', [])
        }
        toppings_by_id = {t.id: t for t in Topping.objects.filter(id__in=all_topping_ids)}

        for key, item in self.cart.items():
            unit_price = Decimal(item['unit_price'])

            if item.get('kind') == 'beverage':
                beverage = beverages_by_id.get(item['beverage_id'])
                if not beverage:
                    continue
                yield {
                    'key': key,
                    'kind': 'beverage',
                    'pizza': beverage,
                    'toppings': [],
                    'size': '',
                    'size_display': '',
                    'quantity': item['quantity'],
                    'unit_price': unit_price,
                    'total_price': unit_price * item['quantity'],
                }
                continue

            pizza = pizzas_by_id.get(item['pizza_id'])
            if not pizza:
                continue
            toppings = [toppings_by_id[tid] for tid in item.get('topping_ids', []) if tid in toppings_by_id]
            size = item.get('size', DEFAULT_SIZE)
            yield {
                'key': key,
                'kind': 'dish',
                'pizza': pizza,
                'toppings': toppings,
                'size': size,
                'size_display': SIZE_LABELS.get(size, ''),
                'quantity': item['quantity'],
                'unit_price': unit_price,
                'total_price': unit_price * item['quantity'],
            }

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(
            Decimal(item['unit_price']) * item['quantity']
            for item in self.cart.values()
        )
