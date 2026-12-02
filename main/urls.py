from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from .views import *



urlpatterns = [
    path('api/', include([
        path('home/', HomePageView.as_view(), name='home'), #главная
        path('tours/', include('Tour.urls')),
        path('contact/', include('contacts.urls')),
        path('about-us/', AboutPageView.as_view(), name='about'),
        path('experience/', include('exeperience.urls')),
        path('departures/', include('departures.urls')),
    ])),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

