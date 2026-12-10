from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from locations.models import Location

@admin.register(Location)
class LocationAdmin(TranslationAdmin):
    list_display = ('place',)