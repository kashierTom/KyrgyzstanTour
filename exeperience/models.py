from django.db import models
from Tour.models import Location

class Experience(models.Model):
    title = models.CharField('Название', max_length=100)
    description = models.TextField()

    locations = models.ManyToManyField(  # локации подключены через MANYtoMANY
        Location,
        related_name='experience',
        verbose_name='Локации'
    )

    def __str__(self):
        return self.title


class Gallery(models.Model):
    title = models.CharField('название', max_length=100, blank=True, null=True)
    picture = models.ImageField(upload_to='gallery/')

    def __str__ (self):
        return self.title or self.picture.name