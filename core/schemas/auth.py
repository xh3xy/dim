from core.enums.permission import Permission
from ninja import Schema
from uuid import UUID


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


class SignUpSchema(Schema):
    email: str
    name: str
    password: str
