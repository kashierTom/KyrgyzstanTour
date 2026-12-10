from django.urls import path

from .views import ExperienceView, GalleryView, ExperienceDetailView

urlpatterns = [
    path('', ExperienceView.as_view(), name='experience'),
    path('gallery/', GalleryView.as_view(), name='gallery'),
    path('<slug:slug>/', ExperienceDetailView.as_view(), name='experience'),
]