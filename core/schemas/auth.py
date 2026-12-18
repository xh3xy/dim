from core.enums import Permission
from core.enums import UserMetadataKey
from core.models import User
from core.schemas.onboarding import OnboardingSchema
from django.http import HttpRequest
from ninja import Schema
from uuid import UUID


class LogoutResponseSchema(Schema):
    successful: bool
    redirectUri: str


class AuthApiKeySchema(Schema):
    id: UUID
    permissions: list[Permission]


class AuthUserSchema(Schema):
    id: UUID
    is_admin: bool
    name: str
    email: str
    quota_usage_in_bytes: int
    quota_size_in_bytes: int | None


class AuthSessionSchema(Schema):
    id: UUID
    has_elevated_permission: bool


# class AuthSharedLinkDto(Schema):
#     id: str
#     expires_at: datetime | None
#     user_id: str
#     # album_id
#     # show_exif
#     # allow_upload
#     # allow_download
#     # password


class AuthSchema(Schema):
    user: AuthUserSchema
    api_key: AuthApiKeySchema | None = None
    # shared_link
    session: AuthSessionSchema | None = None


class LoginDetails(Schema):
    is_secure: bool
    client_ip: str
    device_type: str
    device_os: str
    app_version: str | None


class LoginCredentialSchema(Schema):
    # TODO: better validation
    email: str
    password: str


class LoginResponseSchema(Schema):
    accessToken: str
    userId: UUID
    # TODO: better validation
    userEmail: str
    name: str
    profileImagePath: str
    isAdmin: bool
    shouldChangePassword: bool
    isOnboarded: bool


class SignUpSchema(Schema):
    email: str
    name: str
    password: str


def map_login_response(entity: User, accessToken: str) -> LoginResponseSchema:
    onboarding_metadata: OnboardingSchema | None = None

    for metadata in entity.metadata.all():  # pyright: ignore[reportAttributeAccessIssue]
        if metadata.key == UserMetadataKey.ONBOARDING:
            onboarding_metadata = metadata.value

    return LoginResponseSchema(
        accessToken=accessToken,
        userId=entity.id,
        userEmail=entity.email,
        name=entity.name,
        isAdmin=entity.is_admin,
        profileImagePath=entity.profile_image_path,
        shouldChangePassword=entity.should_change_password,
        isOnboarded=onboarding_metadata.isOnboarded if onboarding_metadata else False,
    )
