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
            'image',
        ]


class TourFeaturesSerializer(serializers.ModelSerializer):
    class Meta:
        model = TourFeatures
        fields = [
            'title',
            'subtitle',
        ]


class AdvantageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advantage
        fields = [
            'title',
            'text',
        ]

class AboutSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutSection
        fields = [
            'title',
            'text',
            'image',
        ]

        def get_text(self, obj):
            return [p.strip() for p in obj.text.split('\n\n') if p.strip()]

class AboutStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutStat
        fields = [
            'value',
            'label',
        ]


class AboutBlockSerializer(serializers.Serializer):
    title = serializers.CharField()
    subtitle = serializers.CharField()
    images = serializers.ListField(child=serializers.URLField())
    sections = AboutSectionSerializer(many=True)
    stats = AboutStatSerializer(many=True)
    video = serializers.CharField()


class AboutPageResponseSerializer(serializers.Serializer):
    whyUs = AdvantageSerializer(many=True)
    about = AboutBlockSerializer()