from rest_framework.response import Response
from rest_framework.views import APIView

from main.models import PageChoices
from main.views import BasePageView

from .serializers import  *


class ExperiencePageView(BasePageView):
    page_key = PageChoices.EXPERIENCE

    def get(self, request):
        page = self.get_page()

        return Response({
            'hero': self.get_hero(request, page),
            'contacts': self.get_contacts(),
        })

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

