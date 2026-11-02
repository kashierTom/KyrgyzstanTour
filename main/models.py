from django.db import models
from django_countries.fields import CountryField

class TitleAndDescriptions(models.Model):
    class Page(models.TextChoices):
            HOME = 'home', 'Главная страница'
            TOURS = 'tours', 'Туры'
            EXPERIENCE = 'experience', 'опыт'


    page = models.CharField('page title', max_length=10, choices=Page.choices)
    title = models.CharField('title', max_length=100)
    subtitle = models.CharField('subtitle', max_length=100, blank=True)
    description = models.TextField("Description")
    # order = models.PositiveIntegerField('порядок показа', default=0)
    is_active = models.BooleanField(default=True)


    class Meta:
        # ordering = ('order','id')
        verbose_name = "Заголовок и описание"
        verbose_name_plural = "Заголовоки и описания"


    def __str__(self):
        return self.title



class ImageSlider (models.Model):
    class Page(models.TextChoices):
        HOME = 'home', 'Главная страница'
        TOURS = 'tours', 'Туры'
        EXPERIENCE = 'experience', 'опыт'

    page = models.CharField('page title',max_length=10,choices=Page.choices)

    image = models.ImageField('image',upload_to='slider/',default='images/default.jpg')

    order = models.PositiveIntegerField('порядок показа',default=0)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')
        verbose_name = "Фото слайдера"
        verbose_name_plural = "Фото слайдера"

    def __str__(self):
        return f'{self.get_page_display()} - {self.order}'



class TourFeatures(models.Model):
    title = models.CharField('title of tour features',max_length=80,default='title')
    subtitle = models.CharField('subtitle of tour features',max_length=100,blank=True)

    def __str__(self):
        return self.title


class Location(models.Model):   # ЛОКАЦИЯ (место, страна)
    place = models.CharField('Место', max_length=80, unique=True)
    country = CountryField('country')

    def __str__(self):
        return f"{self.place} - {self.country}"
