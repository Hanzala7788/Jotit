from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.notes.views import NoteViewSet

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r"notes", NoteViewSet, basename="note")

urlpatterns = [path("", include(router.urls))]
