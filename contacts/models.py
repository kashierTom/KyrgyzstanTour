from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Contact(models.Model):
    number = PhoneNumberField(verbose_name='телефон номер', region="KG", unique=True,null=True, blank=True)
    instagram = models.CharField('Инстаграм', max_length=100, null=True, blank=True)
    telegram = models.CharField('Telegram', max_length=100, null=True, blank=True)
    email = models.EmailField('Email', unique=True, null=True, blank=True)

    def __str__(self):
        return 'Контакты'
