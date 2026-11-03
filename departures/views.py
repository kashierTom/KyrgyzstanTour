from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import Departure
from .serializers import  DepartureSerializer

class DepartureListView(APIView):
    permission_classes = (AllowAny,)

    def get(self,request):
        departures = Departure.objects.filter(
            is_active=True,
            start_date__gt=timezone.localdate(),
        )
        serializer = DepartureSerializer(departures, many=True)

        return Response(serializer.data)


