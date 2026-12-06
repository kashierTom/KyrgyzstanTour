from modeltranslation.translator import TranslationOptions, register

from .models import *


@register(PageContent)
class PageConeTranslationOptions(TranslationOptions):
    fields = ('title','subtitle','description')

@register(TourFeatures)
class TourFeaturesTranslationOptions(TranslationOptions):
    fields = ('title','subtitle')

@register(Advantage)
class AdvantageTranslationOptions(TranslationOptions):
    fields = ('title','text')

@register(AboutSection)
class AboutSectionTranslationOptions(TranslationOptions):
    fields = ('title','text')

@register(AboutStat)
class AboutStateTranslationOptions(TranslationOptions):
    fields = ('value', 'label')
