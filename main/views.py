from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import *
from .serializers import  *


class HomePageView(APIView):

    def get(self, request):
        context = TitleAndDescriptions.objects.filter(
            page=TitleAndDescriptions.Page.HOME,
            is_active=True
        )

        serializer = TitleAndDescriptionsSerializer(
            context, many=True
        )

        return Response(serializer.data)


class ToursPageView(APIView):

    def get(self, request):
        context = TitleAndDescriptions.objects.filter(
            page=TitleAndDescriptions.Page.TOURS,
            is_active=True
        )
        serializer = TitleAndDescriptionsSerializer(
            context, many=True
        )

        return Response(serializer.data)



@api_view(['GET'])
def api_overview(request):
    api_urls ={
        'home': '/api/v1/home/',
        'tours': '/api/v1/tours/',
    }
    return Response(api_urls)


