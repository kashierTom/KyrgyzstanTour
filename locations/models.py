from django.db import models
from django_countries.fields import CountryField


class Location(models.Model):   # ЛОКАЦИЯ (место, страна)
    place = models.CharField('Место', max_length=80, unique=True)
    country = CountryField('country')

    def __str__(self):
        return f"{self.place} - {self.country}"


