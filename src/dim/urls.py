from django.urls import path

from core.api import api, well_known

urlpatterns = [
    path("api/", api.urls),
    path(".well-known/", well_known.urls),
]
