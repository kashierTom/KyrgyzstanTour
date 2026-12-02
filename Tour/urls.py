from django.contrib import admin
from django.urls import path, include

from .views import TourListView, TourDetailView, ToursPageView

urlpatterns = [
    path('tours-page/', ToursPageView.as_view(), name='tours-page'),
    path('', TourListView.as_view(), name='tour-list'),
    path('<int:pk>/', TourDetailView.as_view(), name='tour-detail'),

]