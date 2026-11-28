from django.db import models

from django.db import models


class Animal(models.Model):
    class Species(models.TextChoices):
        DOG = "dog", "ძაღლი"
        CAT = "cat", "კატა"
        RABBIT = "rabbit", "კურდღელი"
        PARROT = "parrot", "თუთიყუში"

    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)
    species = models.CharField(max_length=10, choices=Species.choices)
    age = models.PositiveIntegerField()
    color = models.CharField(max_length=30)
    is_vaccinated = models.BooleanField(default=False)
    is_adopted = models.BooleanField(default=False)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.get_species_display()})"