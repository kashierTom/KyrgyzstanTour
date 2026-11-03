from django.db import models

from Tour.models import Tour
# Create your models here.
class Departure(models.Model):

    tour = models.ForeignKey(
        Tour,
        on_delete=models.CASCADE,
        related_name='departures',
                             )
    start_date = models.DateField('Дата начала')
    is_active = models.BooleanField('Активно', default=True)

    def __str__(self):
        return f'{self.tour.title} - {self.start_date}'
