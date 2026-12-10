import rest_framework.serializers as serializers
from django.utils import translation

from locations.serializers import LocationSerializer
from exeperience.serializers import  GallerySerializer
from .models import Service,  Tour, TourDay


COUNTRY_NAMES = {
    'KG': {'en': 'Kyrgyzstan', 'ru': 'Кыргызстан', 'ky': 'Кыргызстан'},
    'KZ': {'en': 'Kazakhstan', 'ru': 'Казахстан', 'ky': 'Казакстан'},
}


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            'id',
            'name',
            'description',
            'icon',

        ]


class TourDaySerializer(serializers.ModelSerializer):
    dayStart = serializers.IntegerField(source='day_start')
    dayEnd = serializers.IntegerField(source='day_end', allow_null=True)

    class Meta:
        model = TourDay
        fields = ('dayStart', 'dayEnd', 'title', 'text')


class TourSerializer(serializers.ModelSerializer):
    country = LocationSerializer(source='locations', many=True, read_only=True)
    included = ServiceSerializer(source='services', many=True, read_only=True)
    gallery = GallerySerializer(source='galleries',many=True, read_only=True)
    itinerary = TourDaySerializer(source='tour_days', many=True, read_only=True)

    class Meta:
        model = Tour
        fields = ['id',
                  'slug',
                  'title',
                  'country',
                  'days',
                  'price',
                  'type',
                  'season',
                  'summary',
                  'description',
                  'highlights',
                  'itinerary',
                  'included',
                  'gallery',
                  'video',
                  'slug',

                  ]

        def get_country(self, obj):
            lang = translation.get_language() or 'en'
            codes = []
            for loc in obj.locations.all():
                if loc.country_code and loc.country_code not in codes:
                    codes.append(loc.country_code)
            names = [COUNTRY_NAMES.get(c, {}).get(lang) or COUNTRY_NAMES.get(c, {}).get('en', c)
                     for c in codes]
            return ', '.join(names)

