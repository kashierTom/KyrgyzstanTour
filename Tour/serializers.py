import rest_framework.serializers as serializers

from locations.models import Location
from .models import Service,  Tour

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            'id',
            'name',
            'description',
            'icon',

        ]


class TourSerializer(serializers.ModelSerializer):
    country = serializers.ChoiceField(source='locations', choices=Location.objects.all())

    class Meta:
        model = Tour
        fields = ['id',
                  'title',
                  'country',
                  'days',
                  'price',

                  ]


