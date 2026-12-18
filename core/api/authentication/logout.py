from core.api.authentication import authentication_router
from core.enums import ImmichCookie
from core.models import Session
from core.repositories.session import get
from core.schemas.auth import AuthSchema
from core.schemas.auth import LogoutResponseSchema
from core.services.auth import authenticate
from core.services.auth import get_logout_endpoint
from django.db import transaction
from django.http import HttpRequest
from django.http import HttpResponse
from typing import cast


class AuthenticatedHttpRequest(HttpRequest):
    auth: AuthSchema


@authentication_router.post(
    "auth/logout", response=LogoutResponseSchema, auth=authenticate()
)
def logout(request: AuthenticatedHttpRequest, response: HttpResponse):
    auth_type = request.COOKIES.get(ImmichCookie.AUTH_TYPE, "")
    oauth_bearer_token = None

    cast(AuthSchema, request.auth)

    if request.auth.session:
        session = cast(Session, get(request.auth.session.id))
        oauth_bearer_token = session.oauth_bearer_token
        with transaction.atomic():
            session.delete()
            # TODO: Emit

    response.delete_cookie(ImmichCookie.ACCESS_TOKEN)
    response.delete_cookie(ImmichCookie.AUTH_TYPE)
    response.delete_cookie(ImmichCookie.IS_AUTHENTICATED)

    return LogoutResponseSchema(
        successful=True,
        redirectUri=str(get_logout_endpoint(auth_type, oauth_bearer_token)),
    )
