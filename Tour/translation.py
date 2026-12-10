from modeltranslation.translator import TranslationOptions, register

from Tour.models import Service, Tour, TourDay


@register(Tour)
class TourTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle','summary','description','season','highlights', 'difficulty')
    required_languages = ('en',)

@register(TourDay)
class TourDayTranslationOptions(TranslationOptions):
    fields =('title', 'text')

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('name', 'description')