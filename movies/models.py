from django.db import models
from django.contrib.auth.models import User


class Genre(models.TextChoices):
    ACTION = 'Action'
    COMEDIE = 'Comedie'
    DRAME = 'Drame'
    HORREUR = 'Horreur'
    SCIENCE_FICTION = 'Science-fiction'
    ANIMATION = 'Animation'


class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=1000, blank=True, default="")
    director = models.CharField(max_length=200)
    genre = models.CharField(max_length=30, choices=Genre.choices)
    release_year = models.IntegerField()
    duration = models.IntegerField(help_text="Durée en minutes")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title