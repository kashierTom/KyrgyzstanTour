from django.contrib import admin
from django.urls import path, include

from .views import TourListView

urlpatterns = [
    path('', TourListView.as_view(), name='tour-list'),
]