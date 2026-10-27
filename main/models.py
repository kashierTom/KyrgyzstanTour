from django.db import models

# Create your models here.
class MainPagePicture(models.Model):
    pictures = models.ImageField('picture of main page',
                                 upload_to="images/",
                                 blank=True,
                                 null=True,)


    def __str__(self):
        return self.pictures.name


class MainPageTitle(models.Model):
    title = models.CharField('title of main page',max_length=100)
    subtitle = models.CharField('subtitle of main page',max_length=100,blank=True)

    def __str__(self):
        return self.title


class Description(models.Model):
    upper_text = models.TextField("Description")

    class Meta:
        verbose_name = "Description"
        abstract = True


class TourFeatures(models.Model):
    title = models.CharField('title of tour features',max_length=80,default='title')
    subtitle = models.CharField('subtitle of tour features',max_length=100,blank=True)

    def __str__(self):
        return self.title