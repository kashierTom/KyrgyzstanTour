from rest_framework import serializers

from .models import TitleAndDescriptions, ImageSlider

class TitleAndDescriptionsSerializer(serializers.ModelSerializer):
    class Meta:
         model = TitleAndDescriptions
         fields = [
             'id',
             'page',
             'title',
            'subtitle',
            'description',
             'is_active'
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


# class TourFeaturesSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TourFeatures
#         fields = [
#             'id',
#             'title',
#             'subtitle',
#         ]


