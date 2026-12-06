from modeltranslation.translator import TranslationOptions, register

from .models import Experience

@register(Experience)
class ExperienceTranslation(TranslationOptions):
    fields = ('title','text')
