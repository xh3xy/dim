from django.http import HttpRequest

from core.schemas.auth import AuthSchema


class DimAuthenticatedRequest(HttpRequest):
    auth: AuthSchema
