from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import *
from .serializers import  *


class ExperienceView(APIView):

    def get(self, request):
        context = Experience.objects.all()
        serializer = ExperienceSerializer(
            context, many=True
        )
        return Response(serializer.data)

class GalleryView(APIView):
    serializer_class = GallerySerializer

    def get(self, request):
        context = Gallery.objects.all()
        serializer = GallerySerializer(
            context, many=True
        )

        return Response(serializer.data)

