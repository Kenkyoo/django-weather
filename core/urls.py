# core/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("weather", views.weather, name="weather"),
    path("", views.index, name="index"),
]
