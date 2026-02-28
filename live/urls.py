from django.urls import path
from .views import telemetry

urlpatterns = [
    path("api/telemetry", telemetry),
]