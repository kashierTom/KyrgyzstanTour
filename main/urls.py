from django.urls import path, include

from . import views
from .views import *



urlpatterns = [
    path('api/', views.api_overview, name='overview'),
    path('site/', HomePageView.as_view(), name='site'),
    path('api/tours/', ToursPageView.as_view(), name='tours' ),
    path('tours/', include('Tour.urls')),
]