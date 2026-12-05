from modeltranslation.translator import TranslationOptions, register

from Tour.models import Service, Tour, TourDay

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('name','description')

@register(Tour)
class TourTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle','summary','description','season','highlights', 'difficulty')

# @register(TourDay)
# class TourDayTranslationOptions(TranslationOptions):
