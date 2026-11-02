from django.db import models

from main.models import Location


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
    picture = models.ImageField('Фото', upload_to='tour/')
    locations = models.ManyToManyField(                  #локации подключены через MANYtoMANY
        Location,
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
