from ninja import Schema
from core.models import ApiKey
from core.models import Session
from core.enums.permission import Permission
from datetime import datetime
from uuid import UUID

class AuthApiKeyDto(Schema):
    id: UUID
    permissions: list[Permission]


class AuthUserDto(Schema):
    id: UUID
    is_admin: bool
    name: str
    email: str
    quota_usage_in_bytes: int
    quota_size_in_bytes: int | None


class AuthSessionDto(Schema):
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


class AuthDto(Schema):
    user: AuthUserDto
    api_key: AuthApiKeyDto | None = None
    # shared_link
    session: AuthSessionDto | None = None
