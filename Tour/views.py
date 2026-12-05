from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from main.models import  PageChoices
from main.views import BasePageView

from .models import Tour
from .serializers import TourSerializer

class ToursPageView(BasePageView):
    page_key = PageChoices.TOURS

    def get(self, request):
        page = self.get_page()

        return Response({
            'hero': self.get_hero(request, page),
            'contacts': self.get_contacts(),
        })



class TourListView(APIView):
    permission_classes = [AllowAny]
    queryset = Tour.objects.filter(is_active=True).prefetch_related(
        'tour_days', 'locations', 'gallery', 'services'
    )
    def get(self, request):
        tours = Tour.objects.filter(is_active=True)
        serializer = TourSerializer(tours, many=True)
        return Response(serializer.data)



class TourDetailView(APIView):
    permission_classes = [AllowAny]
    queryset = Tour.objects.filter(is_active=True).prefetch_related(
        'tour_days', 'locations', 'gallery', 'services'
    )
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


