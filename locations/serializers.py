from django.utils import translation
from rest_framework import serializers

from .models import Location

COUNTRY_NAMES = {
    'KG': {'en': 'Kyrgyzstan', 'ru': 'Кыргызстан', 'ky': 'Кыргызстан'},
    'KZ': {'en': 'Kazakhstan', 'ru': 'Казахстан', 'ky': 'Казакстан'},
}


class LocationSerializer(serializers.ModelSerializer):
    country = serializers.SerializerMethodField()

    class Meta:
        model = Location
        fields = ['id', 'place', 'country']

    def get_country(self, obj):
        code = getattr(obj.country, 'code', obj.country)
        lang = translation.get_language() or 'en'
        names = COUNTRY_NAMES.get(code, {})
        return names.get(lang) or names.get('en') or getattr(obj.country, 'name', str(code))