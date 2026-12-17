from decimal import Decimal, ROUND_HALF_UP

from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Multiplicatori impliciti folositi ca sa calculam automat preturile Small/Large/La metru
# pornind de la pretul existent al unei pizza (care devine pretul pentru Medium).
# Pot fi ajustati oricand manual din admin, per pizza, dupa ce sunt generati.
SIZE_PRICE_MULTIPLIERS = {
    'small': Decimal('0.8'),
    'medium': Decimal('1'),
    'large': Decimal('1.25'),
    'metru': Decimal('1.8'),
}


def compute_default_size_price(base_price, size):
    """Calculeaza automat pretul unei marimi, pornind de la pretul de baza (Medium)."""
    multiplier = SIZE_PRICE_MULTIPLIERS.get(size, Decimal('1'))
    value = Decimal(base_price) * multiplier
    return value.quantize(Decimal('1'), rounding=ROUND_HALF_UP)


class ProductType(models.Model):
    """
    Tip de produs de nivel superior (ex: Pizza, Burgeri, Platouri), afisat ca
    tab separat pe pagina de meniu. Fiecare Category apartine unui singur tip.
    """
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0, help_text="Ordinea de afisare a tab-ului in meniu (mai mic = primul)")
    has_sizes = models.BooleanField(
        default=True,
        help_text="Bifat: produsele din acest tip au marimi (Small/Medium/Large/La metru), ca la pizza. "
                   "Debifat: fiecare produs are un singur pret, fara alegere de marime (ex: burgeri).",
    )

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Tip produs'
        verbose_name_plural = 'Tipuri produs'

    def __str__(self):
        return self.name


class Category(models.Model):
    product_type = models.ForeignKey(ProductType, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0, help_text="Ordinea de afisare in meniu (mai mic = primul)")

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Topping(models.Model):
    name = models.CharField(max_length=60, unique=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    available = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} (+{self.price} lei)"


class Beverage(models.Model):
    """
    Bautura, oferita separat de pizza (fara categorie/toppinguri) - apare pe
    pagina de detaliu a fiecarei pizza, imediat dupa sectiunea de toppinguri,
    ca produs suplimentar ce poate fi adaugat in cos alaturi de pizza.
    """
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='beverages/', blank=True, null=True)
    available = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Bautura'
        verbose_name_plural = 'Bauturi'

    def __str__(self):
        return self.name


class Dish(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='pizzas')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(
        max_digits=6, decimal_places=2,
        help_text="Pret de referinta (folosit ca baza pentru marimea Medium cand se genereaza automat preturile pe marimi). Odata generate, preturile reale pe marimi se editeaza mai jos, in sectiunea Marimi pizza.",
    )
    image = models.ImageField(upload_to='pizzas/', blank=True, null=True)
    available = models.BooleanField(default=True)
    featured = models.BooleanField(default=False, help_text="Apare in sectiunea 'Recomandarile noastre' de pe pagina de start")
    toppings = models.ManyToManyField(Topping, blank=True, related_name='dishes')

    def __str__(self):
        return self.name

    @property
    def approved_reviews(self):
        return self.reviews.filter(approved=True)

    @property
    def average_rating(self):
        reviews = self.approved_reviews
        if not reviews:
            return 0
        return sum(r.rating for r in reviews) / len(reviews)

    @property
    def average_stars_display(self):
        if not self.approved_reviews.exists():
            return None
        avg = round(self.average_rating)
        return "★" * avg + "☆" * (5 - avg)

    @property
    def available_toppings(self):
        return self.toppings.filter(available=True)

    @property
    def sizes_ordered(self):
        """Toate marimile pizza (inclusiv cele dezactivate), in ordinea Small -> Medium -> Large -> La metru."""
        return sorted(self.sizes.all(), key=lambda s: s.sort_index)

    @property
    def available_sizes_ordered(self):
        """Doar marimile disponibile pentru aceasta pizza (ex: unele pizza nu se fac La metru)."""
        return [s for s in self.sizes_ordered if s.available]

    @property
    def has_multiple_sizes(self):
        """False pentru produse cu un singur pret (ex: burgeri) - ascunde selectorul de marime si 'de la' din preturi."""
        return len(self.available_sizes_ordered) > 1

    @property
    def default_size_code(self):
        """Marimea bifata implicit in formular: Medium daca e disponibila, altfel prima marime disponibila."""
        available = self.available_sizes_ordered
        for s in available:
            if s.size == DishSize.MEDIUM:
                return s.size
        return available[0].size if available else None

    @property
    def starting_price(self):
        """Cel mai mic pret dintre marimile disponibile (folosit pe cardurile din meniu, ex: 'de la 22 lei')."""
        prices = [s.price for s in self.sizes.all() if s.available]
        if prices:
            return min(prices)
        return self.price


class DishSize(models.Model):
    """
    Pretul unei pizza, pe fiecare din cele 4 marimi standard (aceleasi peste tot in meniu).
    Cand o pizza noua e salvata fara nicio marime, se genereaza automat cele 4 (vezi signals.py),
    pornind de la Dish.price ca reper pentru Medium; preturile pot fi ajustate oricand din admin.
    """
    SMALL = 'small'
    MEDIUM = 'medium'
    LARGE = 'large'
    METRU = 'metru'
    SIZE_CHOICES = [
        (SMALL, 'Small'),
        (MEDIUM, 'Medium'),
        (LARGE, 'Large'),
        (METRU, 'La metru'),
    ]
    SIZE_ORDER = {code: index for index, (code, _) in enumerate(SIZE_CHOICES)}

    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='sizes')
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    available = models.BooleanField(
        default=True,
        help_text="Debifeaza daca aceasta pizza nu se face in aceasta marime (ex: nu se face La metru).",
    )

    class Meta:
        unique_together = ('dish', 'size')
        verbose_name = 'Marime pizza'
        verbose_name_plural = 'Marimi pizza'

    def __str__(self):
        return f"{self.get_size_display()} - {self.price} lei"

    @property
    def sort_index(self):
        return self.SIZE_ORDER.get(self.size, 99)


class Section(models.Model):
    """
    Bloc de continut reutilizabil (titlu + subtitlu + imagine), folosit in diverse
    locuri din site (ex: bannerul de pe pagina de start). Adauga o valoare noua in
    Placement cand vrei sa folosesti Section si in alt loc din site.
    """

    class Placement(models.TextChoices):
        HERO = 'hero', 'Banner principal (Acasa)'

    placement = models.CharField(max_length=30, choices=Placement.choices, default=Placement.HERO)
    upper_title = models.CharField(max_length=100, blank=True, help_text="Textul mic afisat deasupra titlului (ex: Copta in vatra pe lemne)")
    title = models.CharField(max_length=150, blank=True, help_text="Titlul mare afisat in sectiune")
    subtitle = models.CharField(max_length=250, blank=True, help_text="Textul secundar afisat sub titlu")
    image = models.ImageField(upload_to='section/', blank=True, null=True, help_text="Imaginea de fundal/ilustrativa a sectiunii")
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Ordinea de afisare (mai mic = primul)")

    class Meta:
        ordering = ['placement', 'order', 'id']
        verbose_name = 'Section'
        verbose_name_plural = 'Section'

    def __str__(self):
        return self.title or f"Sectiune #{self.pk}"


class Favorite(models.Model):
    """
    Pizza salvata la favorite de un user autentificat (buton inima pe carduri si pe
    pagina de detaliu). Fiecare combinatie (user, pizza) apare o singura data.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    pizza = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'pizza')
        ordering = ['-created_at']
        verbose_name = 'Favorit'
        verbose_name_plural = 'Favorite'

    def __str__(self):
        return f"{self.user.username} - {self.pizza.name}"


def get_favorite_pizza_ids(user):
    """
    Multimea id-urilor de pizza favorite ale userului curent - un singur query,
    folosit ca sa marcam inima plina/goala pe carduri fara N+1 queries.
    """
    if not getattr(user, 'is_authenticated', False):
        return set()
    return set(Favorite.objects.filter(user=user).values_list('pizza_id', flat=True))


class Review(models.Model):
    pizza = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    guest_name = models.CharField(max_length=100, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    approved = models.BooleanField(default=False, help_text="Recenzia apare pe site doar dupa ce e bifata aici")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.rating} stars - {self.pizza.name}"

    @property
    def display_name(self):
        if self.guest_name:
            return self.guest_name
        if self.user:
            return self.user.username
        return "Vizitator"

    @property
    def stars_display(self):
        return "★" * self.rating + "☆" * (5 - self.rating)