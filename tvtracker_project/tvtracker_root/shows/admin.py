from django.contrib import admin
from .models import Genre, Show, Season, Episode, Review

admin.site.register(Genre)
admin.site.register(Show)
admin.site.register(Season)
admin.site.register(Episode)
admin.site.register(Review)