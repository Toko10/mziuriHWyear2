from django.db import models


class Coach(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    experience_years = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Session(models.Model):
    INTENSITY_CHOICES = [
        ("low", "დაბალი"),
        ("medium", "საშუალო"),
        ("high", "მაღალი"),
    ]

    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    coach = models.ForeignKey(Coach, on_delete=models.PROTECT, related_name="sessions")
    intensity = models.CharField(max_length=10, choices=INTENSITY_CHOICES)
    price = models.PositiveIntegerField()
    minutes = models.PositiveIntegerField()
    booked = models.PositiveIntegerField(default=0)
    capacity = models.PositiveIntegerField()
    is_outdoor = models.BooleanField(default=False)
    start_date = models.DateField()

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name