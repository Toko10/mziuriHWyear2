from django.shortcuts import get_object_or_404

from .helpers import MENU, page, render_animal, render_list, render_stats
from .models import Animal


def menu(request):
    """მენიუ: მზადაა, აქ არაფერი შეცვალო."""
    links = "".join(f"<li><a href='/animals/{url}'>{text}</a></li>" for url, text in MENU)
    return page("🐾 თავშესაფარი", f"<ul>{links}</ul><p>2. ერთი ცხოველი: მაგ. /animals/luna/</p>")


def all_animals(request):
    animals = Animal.objects.all()
    return render_list("ყველა ცხოველი", animals)


def animal_detail(request, slug):
    animal = get_object_or_404(Animal, slug=slug)
    return render_animal(animal)


def dogs(request):
    animals = Animal.objects.filter(species="dog")
    return render_list("ძაღლები", animals)


def available(request):
    animals = Animal.objects.filter(is_adopted=False)
    return render_list("აყვანა შეიძლება", animals)


def ready(request):
    animals = Animal.objects.filter(is_adopted=False, is_vaccinated=True)
    return render_list("მზადაა სახლისთვის", animals)


def not_dogs(request):
    animals = Animal.objects.exclude(species="dog")
    return render_list("ძაღლების გარდა", animals)


def youngest(request):
    animals = Animal.objects.order_by("age", "name")[:3]
    return render_list("სამი უმცროსი", animals)


def oldest(request):
    animal = Animal.objects.order_by("-age").first()
    return render_animal(animal)


def by_species(request):
    name = request.GET.get("name")
    animals = Animal.objects.filter(species=name)
    return render_list(f"სახეობა: {name}", animals)


def stats(request):
    data = {
        "სულ ცხოველი": Animal.objects.count(),
        "აყვანილი": Animal.objects.filter(is_adopted=True).count(),
        "აყვანა შეიძლება": Animal.objects.filter(is_adopted=False).count(),
        "არის თუთიყუში?": Animal.objects.filter(species="parrot").exists(),
        "კატების სახელები": list(
            Animal.objects.filter(species="cat").values_list("name", flat=True)
        ),
    }
    return render_stats(data)