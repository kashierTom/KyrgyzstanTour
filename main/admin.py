from django.contrib import admin
from .models import *

@admin.register(ImageSlider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('id', 'image', 'order', 'page','is_active')
    list_filter = ('page', 'is_active',)
    list_editable = ('page', 'is_active',)
    ordering = ('page', 'order',)

admin.site.register(TitleAndDescriptions)
admin.site.register(TourFeatures)