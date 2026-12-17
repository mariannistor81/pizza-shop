from django.shortcuts import render
from django.templatetags.static import static
from product.models import Dish, Section, get_favorite_pizza_ids

DEFAULT_HERO_UPPER_TITLE = 'Coapta in vatra pe lemne'
DEFAULT_HERO_TITLE = 'Pizza cum trebuie'
DEFAULT_HERO_SUBTITLE = 'Aluat dospit, sos de rosii coapte, ingrediente proaspete. Alege-ti felia si personalizeaz-o cu toppinguri.'


def home(request):
    featured_pizzas = list(Dish.objects.filter(available=True, featured=True).order_by('?')[:3])
    if len(featured_pizzas) < 3:
        exclude_ids = [d.id for d in featured_pizzas]
        remaining = 3 - len(featured_pizzas)
        extra = list(
            Dish.objects.filter(available=True)
            .exclude(id__in=exclude_ids)
            .order_by('?')[:remaining]
        )
        featured_pizzas += extra

    favorite_ids = get_favorite_pizza_ids(request.user)
    for pizza in featured_pizzas:
        pizza.is_favorited = pizza.id in favorite_ids

    hero_sections = Section.objects.filter(placement=Section.Placement.HERO, active=True)
    default_hero_image = static('img/pizza4.jpg')

    hero_data = [
        {
            'upper_title': section.upper_title or DEFAULT_HERO_UPPER_TITLE,
            'title': section.title or DEFAULT_HERO_TITLE,
            'subtitle': section.subtitle or DEFAULT_HERO_SUBTITLE,
            'image': section.image.url if section.image else default_hero_image,
        }
        for section in hero_sections
    ]
    if not hero_data:
        hero_data = [{
            'upper_title': DEFAULT_HERO_UPPER_TITLE,
            'title': DEFAULT_HERO_TITLE,
            'subtitle': DEFAULT_HERO_SUBTITLE,
            'image': default_hero_image,
        }]

    return render(request, 'home.html', {
        'featured_pizzas': featured_pizzas,
        'hero_data': hero_data,
    })