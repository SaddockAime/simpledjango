"""URL configuration for simpledjango project."""

from django.http import HttpResponse
from django.urls import path


def welcome(request):
    return HttpResponse("Welcome! Thanks for using this app.")


urlpatterns = [
    path("", welcome),
]
