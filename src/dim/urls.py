from django.urls import path

from src.core.api import api

urlpatterns = [
    path("api/", api.urls),
]
