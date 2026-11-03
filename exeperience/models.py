from django.db import models


class Gallery(models.Model):
    picture = models.ImageField(upload_to='gallery/')
    locations = models.ManyToManyField(
        'locations.Location',
        blank=True,
        related_name='galleries',
        verbose_name='Локация'
    )

    tour = models.ManyToManyField(
        'Tour.Tour',
        blank=True,
        related_name='galleries',
    )

    def __str__(self):
        return self.picture.name



class Experience(models.Model):
    title = models.CharField('Название', max_length=100)
    locations = models.ManyToManyField(
        'locations.Location',
        blank=False,
        related_name='experiences',
        verbose_name='Локация'
    )
    text = models.CharField(verbose_name='Короткая история', max_length=100, blank=True, null=True)
    gallery = models.ManyToManyField(
        Gallery,
        blank=False,
        related_name='experiences',
        verbose_name='Галлерея'

    )

    def __str__(self):
        return self.title


