from django.contrib import admin
from django.urls import path, include

from .views import DepartureListView

urlpatterns = [
    path('', DepartureListView.as_view()),
]