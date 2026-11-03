import rest_framework.serializers as serializers

from .models import *

class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = (
            'title',

        )


class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = (
            'id',
            # 'title',
            'picture'
        )