from django.db import models
from django.db.models import ManyToManyField


class Service(models.Model):
    name = models.CharField(max_length=80)
    description = models.CharField(max_length=300)
    icon = models.ImageField(upload_to='service/', blank=True, null=True)

    def __str__(self):
        return self.name



class Tour(models.Model):                               #ТУР
    title = models.CharField('Название',max_length=80, unique=True)
    subtitle = models.CharField('Подзаголовок', max_length=80)
    description = models.TextField('Описание ')
    price = models.PositiveBigIntegerField('Цена')
    days = models.PositiveBigIntegerField('Дней', default=0)
    type = models.CharField('Тип тура', null=True, max_length=15)
    season = models.CharField('Сезон', null=True, max_length=30)
    summary = models.CharField('Краткое описание', null=True)
    highlights = models.JSONField(default=list, blank=True, null=True)
    picture = models.ImageField('Фото', upload_to='tour/')
    gallery = ManyToManyField(
        'exeperience.Gallery',
        related_name='gallery',
        verbose_name='Фотографии'
    )
    video = models.URLField(max_length=200, blank=True, null=True)

    locations = models.ManyToManyField(                  #локации подключены через MANYtoMANY
        'locations.Location',
        related_name='tours',
        verbose_name='Локации'
    )
    services = models.ManyToManyField(
        Service,
        related_name='services',
        verbose_name='услуги',
        blank=True
    )

    is_active = models.BooleanField(default=True)           #Делает тур активным и неактивным


    def __str__(self):
        return self.title

    class Meta:
        db_table = 'tour'
        ordering = ['-pk']


class TourDay(models.Model):
    tour = models.ForeignKey(
        Tour,
        related_name='tour_days',
        on_delete=models.CASCADE,
    )
    title = models.CharField('День, Локации', max_length=80, unique=True, null=True)
    subtitle = models.CharField('Краткое описание', max_length=80, blank=True, null=True)
    text = models.JSONField('',default=list, blank=True, null=True)
    bullets = models.JSONField('Список пунктов',default=list, blank=True, null=True)
    activities = models.CharField('Активности', max_length=80, blank=True, null=True)
    overnight = models.CharField('Ночевка', max_length=80, blank=True, null=True)

