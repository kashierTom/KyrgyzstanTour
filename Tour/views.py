from turtledemo.penrose import star

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import Tour
from .serializers import TourSerializer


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


