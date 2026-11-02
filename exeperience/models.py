from django.db import models
from Tour.models import Location


class Gallery(models.Model):
    picture = models.ImageField(upload_to='gallery/')
    locations = models.ManyToManyField(
        Location,
        blank=True,
        null=True,
        related_name='Gallery',
        verbose_name='Галлерея'
    )

    def __str__(self):
        return self.title or self.picture.name



class Experience(models.Model):
    title = models.CharField('Название', max_length=100)
    locations = models.ManyToManyField(
        Location,
        blank=True,
        null=True,
        related_name='Gallery',
        verbose_name='Галлерея'
    )
    text = models.CharField(verbose_name='Короткая история', max_length=100, blank=True, null=True)
    gallery = models.ManyToManyField(
        Gallery,
        related_name='Experience',

    )

    def __str__(self):
        return self.title


