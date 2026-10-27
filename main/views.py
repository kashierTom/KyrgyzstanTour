# main/views.py

from django.shortcuts import render
from .models import *


def index(request):
    content = MainPagePicture.objects.first()

    features = TourFeatures.objects.filter(
        is_active=True
    ).order_by("order")

    context = {
        "content": content,
        "features": features,
    }

    return render(request, "main/index.html", context)