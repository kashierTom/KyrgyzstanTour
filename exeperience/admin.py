from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import *


@admin.register(Experience)
class ExperienceAdmin(TranslationAdmin):
    list_display = ('title','text')
    prepopulated_fields = {'slug':('title',)}

admin.site.register(Gallery)