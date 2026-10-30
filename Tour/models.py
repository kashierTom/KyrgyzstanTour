from django.db import models



class Location(models.Model):
    place = models.CharField('Место', max_length=80, unique=True)
    country = models.CharField('Стран', max_length=80)

    def __str__(self):
        return f"{self.place} - {self.country}"


class Tour(models.Model):
    title = models.CharField('Название',max_length=80, unique=True)
    subtitle = models.CharField('Подзаголовок', max_length=80)
    description = models.TextField('Описание ')
    price = models.PositiveBigIntegerField('Цена')
    picture = models.ImageField('Фото', upload_to='pictures/')
    locations = models.ManyToManyField(
        Location,
        related_name='tours',
        verbose_name='Локации'
    )
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.title

    class Meta:
        db_table = 'tour'
        ordering = ['-pk']
