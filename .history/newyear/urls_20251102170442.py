from django.urls import path
from . import views

urlpatterns = [
    path("", views.anniversary, name="anniversary")
]