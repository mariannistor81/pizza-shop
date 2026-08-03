from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Category(models.Model):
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
    price = models.DecimalField(max_digits=6, decimal_places=2)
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