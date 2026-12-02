from django.urls import path, include

from contacts.views import ContactView
from . import views
from .views import *



urlpatterns = [
    path('api/', views.api_overview, name='overview'),
    path('site/', HomePageView.as_view(), name='site'),
    path('tour/', ToursPageView.as_view(), name='tours' ),
    path('tours/', include('Tour.urls')),
    path('contact/', include('contacts.urls')),
]