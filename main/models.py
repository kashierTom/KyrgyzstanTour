from django.db import models

# Create your models here.
class MainPagePicture(models.Model):
    pictures = models.ImageField('picture of main page',upload_to="images/")

    def __str__(self):
        return self.pictures.name
