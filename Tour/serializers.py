import rest_framework.serializers as serializers

from locations.models import Location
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
    country = serializers.ChoiceField(source='locations', choices=Location.objects.all())
    included = ServiceSerializer(many=True, read_only=True)
    itinerary = TourDaySerializer(read_only=True)
    gallery = GallerySerializer(many=True, read_only=True)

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

