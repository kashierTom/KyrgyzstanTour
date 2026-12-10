from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline

from .models import Tour,  Service, TourDay

class TourDayInline(TranslationTabularInline):
    model = TourDay
    extra = 1

class ServiceInline(TranslationTabularInline):
    model = Service
    extra = 1

@admin.register(Tour)
class TourAdmin(TranslationAdmin):
    # group_fieldsets = True
    inlines = [TourDayInline, ServiceInline]
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Service)
class ServiceAdmin(TranslationAdmin):
    list_display =('name', 'description')

admin.site.register(TourDay)