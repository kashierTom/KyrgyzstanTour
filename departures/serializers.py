from rest_framework import serializers

from .models import Departure

class DepartureSerializer(serializers.ModelSerializer):
    tourId = serializers.IntegerField(source='tour.id', read_only=True)
    tourTitle = serializers.CharField(source='tour.title', read_only=True)
    days = serializers.IntegerField(source='tour.days', read_only=True)
    price = serializers.IntegerField(source='tour.price', read_only=True)
    date = serializers.DateField(source='start_date', read_only=True)

    class Meta:
        model = Departure
        fields = [
            'id',
            'tourId',
            'tourTitle',
            'days',
            'date',
            'price',

        ]

