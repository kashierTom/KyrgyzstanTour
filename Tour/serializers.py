import rest_framework.serializers as serializers

from locations.serializers import LocationSerializer
from exeperience.serializers import  GallerySerializer
from .models import Service,  Tour, TourDay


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
    class Meta:
        model = TourDay
        fields = ['id',
                  'title',
                  'subtitle',
                  'text',
                  'bullets',
                  'activities',
                  'overnight',
        ]


class TourSerializer(serializers.ModelSerializer):
    country = LocationSerializer(source='locations', many=True, read_only=True)
    included = ServiceSerializer(source='services', many=True, read_only=True)
    itinerary = TourDaySerializer(source='tour_days', many=True, read_only=True)
    gallery = GallerySerializer(source='galleries',many=True, read_only=True)

    class Meta:
        model = Tour
        fields = ['id',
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

                  ]

