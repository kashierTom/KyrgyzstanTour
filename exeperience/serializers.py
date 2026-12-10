from email.mime import image

import rest_framework.serializers as serializers

from .models import *

class ExperienceSerializer(serializers.ModelSerializer):
    picture = serializers.SerializerMethodField()
    locations = serializers.StringRelatedField(many=True)

    class Meta:
        model = Experience
        fields = (
            ('id','slug', 'title', 'text', 'locations', 'picture')

        )

    def get_picture(self, obj):
        return [g.picture.url for g in obj.gallery.all() if g.picture]


class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = (
            'id',
            # 'title',
            'picture'
        )