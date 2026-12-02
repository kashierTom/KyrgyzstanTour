from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView

import contacts
from Tour.models import Tour
from Tour.serializers import TourSerializer
from contacts.models import Contact
from contacts.serializers import ContactSerializer

from .models import *
from .serializers import *

class BasePageView(APIView):
    page_key = None  # переопределяется в наследнике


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



class HomePageView(APIView):

    def get(self, request):
        ctx = {'request': request}

        home = PageContent.objects.filter(page=PageChoices.HOME, is_active=True).first()
        slider = ImageSlider.objects.filter(page=PageChoices.HOME, is_active=True)
        highlights = TourFeatures.objects.filter(is_active=True)
        trust = Advantage.objects.filter(kind=Advantage.Kind.TRUST, is_active=True)
        contacts = Contact.objects.first()

        return Response({
            'name': 'KyrgyzstanTourTrip',
            'hero': {
                'title': home.title if home else '',
                'subtitle': home.subtitle if home else '',
                'images': ImageSliderSerializer(slider, many=True, context=ctx).data,
            },
            'trust': AdvantageSerializer(trust, many=True).data,
            'mission': home.description if home else '',
            'highlights': TourFeaturesSerializer(highlights, many=True).data,
            'contacts': ContactSerializer(contacts).data if contacts else {},
        })


class AboutPageView(BasePageView):
    page_key = PageChoices.ABOUT
    from drf_spectacular.utils import extend_schema

    @extend_schema(responses=AboutPageResponseSerializer)
    def get(self, request):
        page = self.get_page()
        ctx = {'request': request}

        slider = ImageSlider.objects.filter(page=self.page_key, is_active=True)
        why_us = Advantage.objects.filter(kind=Advantage.Kind.WHY_US, is_active=True)
        sections = AboutSection.objects.filter(is_active=True)
        stats = AboutStat.objects.filter(is_active=True)

        return Response({
            'whyUs': AdvantageSerializer(why_us, many=True).data,
            'about': {
                'title': page.title if page else '',
                'subtitle': page.subtitle if page else '',
                'image': ImageSliderSerializer(slider, many=True, context=ctx).data,
                'sections': AboutSectionSerializer(sections, many=True, context=ctx).data,
                'stats': AboutStatSerializer(stats, many=True).data,
                'video': page.video_url if page else '',
            },
        })


