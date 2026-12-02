from xxlimited import Str

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

import contacts
from Tour.models import Tour
from Tour.serializers import TourSerializer
from contacts.models import Contact

from .models import *
from .serializers import PageContentSerializer, ImageSliderSerializer, TourFeaturesSerializer


class HomePageView(APIView):

    def get(self, request):
        home = PageContent.objects.filter(
            page=PageChoices.HOME,
            is_active=True
        ).first()

        toursBanner = Tour.objects.filter(
            is_active=True

        )

        slider = ImageSlider.objects.filter(
            page=PageChoices.HOME,
            is_active=True
        ).order_by('order')

        highlights = TourFeatures.objects.filter(
            is_active=True
        ).order_by('order')

        contacts = Contact.objects.first(
        )

        data = {
            'name': "KyrgyzstanTourTrip",
            'hero': {
                'title': home.title if home else '',
                'subtitle': home.subtitle if home else '',
                'images': ImageSliderSerializer(slider, many=True, context={'request': request}).data
            },
            # 'trust': TourFeaturesSerializer(trust, many=True, context={'request': request}).data,
            'mission': "*****",
            'highlights': [{
                'title': highlights.title if highlights else '',
                'text': highlights.text if highlights else '',
            }],
            'contacts': {'phone': str(contacts.number) if contacts else '', 'whatsapp':str(contacts.number) if contacts else '', 'email':contacts.email if contacts else '', 'instagram': contacts.instagram if contacts else '',},

        }

        return Response(data)





class ToursPageView(APIView):
        def get(self, request):
            tours = PageContent.objects.filter(
                page=PageChoices.TOURS,
            )
            return Response(tours)


@api_view(['GET'])
def api_overview(request):
    api_urls ={
        'home': '/api/v1/home/',
        'tours': '/api/v1/tours/',
    }
    return Response(api_urls)


