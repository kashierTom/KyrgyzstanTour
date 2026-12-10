from django.db import models
from django.utils.text import slugify


class Gallery(models.Model):
    picture = models.ImageField(upload_to='gallery/')
    locations = models.ManyToManyField(
        'locations.Location',
        blank=True,
        related_name='galleries',
        verbose_name='Локация'
    )

    def __str__(self):
        return self.picture.name



class Experience(models.Model):
    slug = models.SlugField('Адрес(SLUG)', max_length=100, unique=True, null=True)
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
    is_active = models.BooleanField('Активна', default=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(getattr(self, 'title_en', None) or self.title)
            slug, n = base, 2
            while Experience.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base}-{n}'
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)


