from django.urls import path
from . import views

app_name = "shelter"

urlpatterns = [
    path("", views.menu, name="menu"),
    path("all/", views.all_animals, name="all"),
    path("dogs/", views.dogs, name="dogs"),
    path("available/", views.available, name="available"),
    path("ready/", views.ready, name="ready"),
    path("not-dogs/", views.not_dogs, name="not_dogs"),
    path("youngest/", views.youngest, name="youngest"),
    path("oldest/", views.oldest, name="oldest"),
    path("species/", views.by_species, name="by_species"),
    path("stats/", views.stats, name="stats"),
    # slug ბოლოს: თორემ "dogs/" და "stats/"-ს slug-ად ჩათვლიდა
    path("<slug:slug>/", views.animal_detail, name="detail"),
]