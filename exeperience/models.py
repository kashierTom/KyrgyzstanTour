from django.db import models
from Tour.models import Location

class Experience(models.Model):
    title = models.CharField('Название', max_length=100)

    def __str__(self):
        return self.title


class Gallery(models.Model):
    title = models.CharField('название', max_length=100, blank=True, null=True)
    picture = models.ImageField(upload_to='gallery/')

    locations = models.ManyToManyField(
        Location,
        blank=True,
        null=True,
        related_name='Gallery',
        verbose_name='Галлерея'
    )


    def __str__ (self):
        return self.title or self.picture.name