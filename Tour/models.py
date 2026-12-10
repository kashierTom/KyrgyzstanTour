from django.db import models
from django.db.models import ManyToManyField
from django.template.defaultfilters import slugify


class Difficulty(models.TextChoices):
    EASY = 'Easy','Easy'
    MEDIUM = 'Medium','Medium'
    HARD = 'Hard','Hard'


class Tour(models.Model):
    slug = models.SlugField('Адрес (SLUG)',max_length=100, unique=True, blank=True)
    title = models.CharField('Название',max_length=80, unique=True)
    subtitle = models.CharField('Подзаголовок', max_length=80)
    summary = models.CharField('Краткое описание', null=True)
    description = models.TextField('Описание ')
    price = models.PositiveBigIntegerField('Цена')
    days = models.PositiveBigIntegerField('Дней', default=0)
    type = models.CharField('Тип тура', null=True, max_length=15)
    season = models.CharField('Сезон', null=True, max_length=30)

    difficulty = models.CharField('Сложность', max_length=10,
                                  choices=Difficulty.choices, default=Difficulty.EASY)
    altitude = models.PositiveIntegerField('Максимальная высота, м', null=True, blank=True)
    group_min = models.PositiveSmallIntegerField('Минимум человек', default=2)
    group_max = models.PositiveSmallIntegerField('Максимум человек', default=5)
    highlights = models.JSONField(default=list, blank=True, null=True)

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
    # services = models.ManyToManyField(
    #     Service,
    #     related_name='services',
    #     verbose_name='услуги',
    #
    #     blank=True
    # )

    is_active = models.BooleanField(default=True)           #Делает тур активным и неактивным


    def __str__(self):
        return self.title


    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(getattr(self, 'title_en', None) or self.title)
            slug, n = base, 2
            while Tour.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base}-{n}'
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'tour'
        ordering = ['-pk']


class TourDay(models.Model):
    tour = models.ForeignKey(
        Tour, related_name='tour_days', on_delete=models.CASCADE, verbose_name='Тур')
    day_start = models.PositiveSmallIntegerField('С дня')
    day_end = models.PositiveSmallIntegerField(
        'По день', null=True, blank=True,
        help_text='Заполняй, только если пункт занимает несколько дней')
    title = models.CharField('Заголовок', max_length=100)
    text = models.CharField('Описание', max_length=200)

    class Meta:
        ordering = ('day_start',)
        verbose_name = 'День тура'
        verbose_name_plural = 'Дни тура'
        constraints = [
            models.UniqueConstraint(fields=['tour', 'day_start'], name='unique_day_start_per_tour'),
        ]

    def __str__(self):
        return f'{self.tour} - {self.title}'



class Service(models.Model):
    tour = models.ForeignKey(
        'Tour', on_delete=models.CASCADE,
        related_name='services', verbose_name='Тур')
    name = models.CharField(max_length=80)
    description = models.CharField(max_length=300)
    icon = models.ImageField(upload_to='service/', blank=True, null=True)

    def __str__(self):
        return self.name
