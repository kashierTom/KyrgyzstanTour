from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from main.models import PageContent, ImageSlider, PageChoices
from main.serializers import ImageSliderSerializer
from contacts.models import Contact
from contacts.serializers import ContactSerializer

from .models import Tour
from .serializers import TourSerializer

class ToursPageView(APIView):
    page_key = PageChoices.TOURS  # переопределяется в наследнике

    def get_page(self):
        return PageContent.objects.filter(page=self.page_key, is_active=True).first()

    def get_hero(self, request, page):
        slider = ImageSlider.objects.filter(page=self.page_key, is_active=True)
        return {
            'title': page.title if page else '',
            'subtitle': page.subtitle if page else '',
            'images': ImageSliderSerializer(slider, many=True, context={'request': request}).data,
        }

    def get_contacts(self):
        contacts = Contact.objects.first()
        return ContactSerializer(contacts).data if contacts else {}



class TourListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        tours = Tour.objects.filter(is_active=True)
        serializer = TourSerializer(tours, many=True)
        return Response(serializer.data)



class TourDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        try:
            tour = Tour.objects.get(pk=pk, is_active=True)
        except Tour.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = TourSerializer(
            tour,
            context={'request': request}
        )

        return Response(serializer.data)


