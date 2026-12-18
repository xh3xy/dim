from datetime import timedelta

from django.http import HttpRequest
from django.http.request import HttpHeaders
from django.utils import timezone
from loguru import logger
from ninja.errors import HttpError

from src.core.constants import LOGIN_URL
from src.core.enums import AuthType, ImmichCookie, ImmichHeader, ImmichQuery, Permission
from src.core.models import Session, User
from src.core.repositories.api_key import get_key
from src.core.repositories.crypto import hash_sha256, random_bytes_as_text
from src.core.repositories.session import get_by_token
from src.core.repositories.user import has_admin
from src.core.schemas.auth import (
    AuthApiKeySchema,
    AuthSchema,
    AuthSessionSchema,
    AuthUserSchema,
    LoginDetails,
    LoginResponseSchema,
    map_login_response,
)
from src.core.utils.access import is_granted
from src.core.utils.request import get_user_agent_details
from src.dim.config import config


def create_login_response(
    user: User,
    login_details: LoginDetails,
    oauth_sid: str | None = None,
    oauth_bearer_token: str | None = None,
) -> LoginResponseSchema:
    token = random_bytes_as_text(32)
    hashed = hash_sha256(token)

    Session.objects.create(
        user=user,
        token=hashed,
        device_type=login_details.device_type,
        device_os=login_details.device_os,
        app_version=login_details.app_version,
        oauth_sid=oauth_sid,
        oauth_bearer_token=oauth_bearer_token,
    )

    return map_login_response(user, token)


def validate_api_key(key: str) -> AuthSchema:
    hashed = hash_sha256(key)
    api_key = get_key(hashed)

    if api_key:
        return AuthSchema(
            user=AuthUserSchema(
                id=api_key.user.id,
                is_admin=api_key.user.is_admin,
                name=api_key.user.name,
                email=api_key.user.email,
                quota_usage_in_bytes=api_key.user.quota_usage_in_bytes,
                quota_size_in_bytes=api_key.user.quota_size_in_bytes,
            ),
            api_key=AuthApiKeySchema(
                id=api_key.id,
                permissions=api_key.permissions,
            ),
        )

    raise HttpError(401, "Invalid API key")


def validate_session(token: str, headers: HttpHeaders) -> AuthSchema:
    hashed = hash_sha256(token)
    session = get_by_token(hashed)

    if session:
        device_type, device_os, app_version = get_user_agent_details(headers)

        now = timezone.now()
        updated_at = session.updated_at
        diff = now - updated_at

        if diff > timedelta(hours=1) or app_version != session.app_version:
            session.updated_at = now
            session.app_version = app_version
            session.device_os = device_os
            session.device_type = device_type
            session.save(
                update_fields=["updated_at", "app_version", "device_os", "device_type"]
            )

        has_elevated_permission = False

        if session.pin_expires_at:
            pin_expires_at = session.pin_expires_at
            has_elevated_permission = pin_expires_at > now

            if has_elevated_permission and now + timedelta(minutes=5) > pin_expires_at:
                session.pin_expires_at = now + timedelta(minutes=5)
                session.updated_at = now
                session.save(update_fields=["pin_expires_at", "updated_at"])

        return AuthSchema(
            user=AuthUserSchema(
                id=session.user.id,
                is_admin=session.user.is_admin,
                name=session.user.name,
                email=session.user.email,
                quota_usage_in_bytes=session.user.quota_usage_in_bytes,
                quota_size_in_bytes=session.user.quota_size_in_bytes,
            ),
            session=AuthSessionSchema(
                id=session.id,
                has_elevated_permission=has_elevated_permission,
            ),
        )

    raise HttpError(401, "Invalid user token")


def get_bearer_token(headers: HttpHeaders):
    scheme, _, token = headers.get("authorization", "").partition(" ")

    if scheme.lower() == "bearer" and token:
        return token

    return None


def get_cookie_token(cookies: dict[str, str]):
    return cookies.get(ImmichCookie.ACCESS_TOKEN)


def validate(request: HttpRequest) -> AuthSchema:
    headers = request.headers
    query = request.GET
    cookies = request.COOKIES

    share_key = headers.get(ImmichHeader.SHARED_LINK_KEY) or query.get(
        ImmichQuery.SHARED_LINK_KEY
    )
    share_slug = headers.get(ImmichHeader.SHARED_LINK_SLUG) or query.get(
        ImmichQuery.SHARED_LINK_SLUG
    )
    session = (
        headers.get(ImmichHeader.USER_TOKEN)
        or headers.get(ImmichHeader.SESSION_TOKEN)
        or query.get(ImmichQuery.SESSION_KEY)
        or get_bearer_token(headers)
        or get_cookie_token(cookies)
    )
    api_key = headers.get(ImmichHeader.API_KEY) or query.get(ImmichQuery.API_KEY)

    # TODO: Implement
    if share_key:
        # validateSharedLinkKey
        pass

    # TODO: Implement
    if share_slug:
        # validateSharedLinkSlug
        pass

    if session:
        return validate_session(session, headers)

    if api_key:
        return validate_api_key(api_key)

    raise HttpError(401, "Authentication required")


def authenticate(
    *,
    admin: bool = False,
    permission: Permission | None = None,
    shared_link: bool = False,
):
    def check(request: HttpRequest) -> AuthSchema:
        authdto = validate(request)

        if admin and not authdto.user.is_admin:
            logger.warning(f"Denied access to admin only route: {request.path}")
            raise HttpError(403, "Forbidden")

        # TODO: Implement
        # if authdto.shared_link

        if (
            authdto.api_key
            and permission
            and not is_granted([permission], authdto.api_key.permissions)
        ):
            raise HttpError(401, f"Missing required permission: {permission}")

        return authdto

    return check


def authenticate_setup(request: HttpRequest):
    if config.allow_setup and not has_admin():
        return True
    raise HttpError(400, "Admin setup is not available")


def get_logout_endpoint(auth_type: str, oauth_bearer_token: str | None = None):
    if auth_type != AuthType.OAUTH:
        return LOGIN_URL

    # TODO: Continue here
