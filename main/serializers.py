from rest_framework import serializers

from .models import PageContent, ImageSlider, TourFeatures, Advantage, AboutSection, AboutStat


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


class AdvantageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advantage
        fields = [
            'id',
            'title',
            'is_active',
        ]

class AboutSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutSection
        fields = [
            'id',
            'title',
            'text',
            'image',
            'is_active',
        ]

class AboutStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutStat
        fields = [
            'id',
            'value',
            'label',
            'is_active',
        ]


