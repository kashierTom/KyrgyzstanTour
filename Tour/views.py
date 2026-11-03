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