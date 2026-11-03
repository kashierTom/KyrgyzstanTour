from rest_framework import serializers

from .models import Location

class LocationSerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True)
    class Meta:
        model = Location
        fields = ['id','place', 'country']

