from django.http import HttpResponse

MENU = [
    ("all", "1. ყველა ცხოველი"),
    ("dogs", "3. ძაღლები"),
    ("available", "4. აყვანა შეიძლება"),
    ("ready", "5. მზადაა სახლისთვის"),
    ("not-dogs", "6. ძაღლების გარდა"),
    ("youngest", "7. სამი უმცროსი"),
    ("oldest", "8. ყველაზე უფროსი"),
    ("species/?name=cat", "9. სახეობით"),
    ("stats", "10. სტატისტიკა"),
]


def page(title, body):
    """ყველა გვერდის საერთო ჩარჩო."""
    return HttpResponse(
        f"<h1>{title}</h1>{body}"
        "<hr><a href='/animals/'>← მენიუ</a>"
    )


def render_list(title, animals):
    """აჩვენებს ცხოველების სიას. animals = QuerySet ან list."""
    if animals is None:
        return page(title, "<p>⚠️ ეს view ჯერ არ დაწერილა (TODO)</p>")
    if not animals:
        return page(title, "<p>ვერავინ მოიძებნა</p>")
    items = "".join(
        f"<li><a href='/animals/{a.slug}/'>{a.name}</a>"
        f" · {a.get_species_display()} · {a.age} წლის</li>"
        for a in animals
    )
    return page(f"{title} ({len(animals)})", f"<ul>{items}</ul>")


def render_animal(animal):
    """აჩვენებს ერთი ცხოველის დეტალებს."""
    if animal is None:
        return page("ცხოველი", "<p>⚠️ ეს view ჯერ არ დაწერილა (TODO)</p>")
    yes_no = lambda v: "კი" if v else "არა"
    return page(
        animal.name,
        f"<p>სახეობა: {animal.get_species_display()}</p>"
        f"<p>ასაკი: {animal.age} წლის · ფერი: {animal.color}</p>"
        f"<p>აცრილია: {yes_no(animal.is_vaccinated)} · აუყვანიათ: {yes_no(animal.is_adopted)}</p>",
    )


def render_stats(stats):
    """აჩვენებს dict-ს ცხრილად: {"სულ": 10, ...}."""
    rows = "".join(f"<tr><td>{k}</td><td><b>{v}</b></td></tr>" for k, v in stats.items())
    return page("სტატისტიკა", f"<table>{rows}</table>")