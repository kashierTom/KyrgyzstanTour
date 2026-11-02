from django.urls import path

from .views import ExperienceView, GalleryView


urlpatterns = [
    path('api/', ExperienceView.as_view(), name='experience'),
    path('gallery/api/', GalleryView.as_view(), name='gallery'),
]