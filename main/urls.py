from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve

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
]

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]