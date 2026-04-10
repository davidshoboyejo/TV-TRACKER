from django.db import models
from django.contrib.auth.models import User


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Show(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    first_aired = models.DateField(null=True, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='shows/', blank=True)

    def __str__(self):
        return self.title


class Season(models.Model):
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    season_number = models.IntegerField()
    summary = models.TextField(blank=True)

    def __str__(self):
        return f"{self.show.title} - Season {self.season_number}"


class Episode(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
    episode_number = models.IntegerField()
    title = models.CharField(max_length=200)
    synopsis = models.TextField(blank=True)
    air_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.show.title} - {self.rating}"