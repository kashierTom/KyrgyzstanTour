from django.core.paginator import Page
from django.db import models

class PageChoices(models.TextChoices):
    HOME = 'home', 'Главная страница'
    ABOUT = 'about', 'О нас'
    TOURS = 'tours', 'Туры'
    EXPERIENCE = 'experience', 'Опыт'


class PageContent(models.Model):
    page = models.CharField('page title', max_length=30, choices=PageChoices.choices, unique=True)
    title = models.CharField('title', max_length=100)
    subtitle = models.CharField('subtitle', max_length=100, blank=True)
    description = models.TextField("Description", blank=True)                      # home = mission
    video_url = models.URLField("Video", blank=True)                               # about
    is_active = models.BooleanField(default=True)


    class Meta:
        verbose_name = "Заголовок и описание"
        verbose_name_plural = "Заголовоки и описания"


    def __str__(self):
        return self.get_page_display()



class ImageSlider (models.Model):
    page = models.CharField('page title',max_length=10,choices=PageChoices.choices)
    image = models.ImageField('image',upload_to='slider/')
    order = models.PositiveIntegerField('порядок показа',default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')
        verbose_name = "Фото слайдера"
        verbose_name_plural = "Фото слайдера"

    def __str__(self):
        return f'{self.get_page_display()} - {self.order}'



class TourFeatures(models.Model):      #HIGHLIGHTS
    title = models.CharField('title of tour features',max_length=80,default='title')
    subtitle = models.CharField('subtitle of tour features',max_length=100,blank=True)
    order = models.PositiveIntegerField('order of tour features',default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')

    def __str__(self):
        return self.title


class Advantage(models.Model):
    class Kind(models.TextChoices):
        TRUST = 'trust', 'Доверие'
        WHY_US = 'why_us', 'Почему мы'

    kind = models.CharField('kind',max_length=10,choices=Kind.choices)
    title = models.CharField('title',max_length=150)
    text = models.TextField('text',blank=True)
    order = models.PositiveIntegerField('order',default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')

    def __str__(self):
        return self.title


class AboutSection(models.Model): #О нас
    title = models.CharField('title',max_length=150)
    text = models.TextField('text',blank=True)
    image = models.ImageField('image',upload_to='about/', blank=True)
    order = models.PositiveIntegerField('order',default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')

    def __str__(self):
        return self.title


class AboutStat(models.Model): #статистика компании
    value = models.CharField('value',max_length=100)
    label = models.CharField('label',max_length=100)
    order = models.PositiveIntegerField('order',default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order','id')

    def __str__(self):
        return self.label
