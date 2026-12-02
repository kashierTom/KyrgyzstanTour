from django.contrib import admin
from .models import *

@admin.register(ImageSlider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('id', 'image', 'order', 'page','is_active')
    list_filter = ('page', 'is_active',)
    list_editable = ('page', 'is_active',)
    ordering = ('page', 'order',)


@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ('page', 'title', 'is_active')
    list_filter = ('is_active',)


@admin.register(TourFeatures)
class TourFeaturesAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(Advantage)
class AdvantageAdmin(admin.ModelAdmin):
    list_display = ('title', 'kind', 'order', 'is_active')
    list_filter = ('kind', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(AboutStat)
class AboutStatAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'order', 'is_active')
    list_editable = ('order', 'is_active')