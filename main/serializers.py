from rest_framework import serializers

from .models import PageContent, ImageSlider, TourFeatures

class PageContentSerializer(serializers.ModelSerializer):
    class Meta:
         model = PageContent
         fields = [
             'id',
             'page',
             'title',
            'subtitle',
            'description',
             'video_url',
             'is_active',
         ]


class ImageSliderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageSlider
        fields = [
            'id',
            'page',
            'image',
            'order',
            'is_active',
        ]


class TourFeaturesSerializer(serializers.ModelSerializer):
    class Meta:
        model = TourFeatures
        fields = [
            'id',
            'title',
            'subtitle',
            'order',
            'is_active',
        ]


