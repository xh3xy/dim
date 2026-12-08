from ninja import Schema
from core.enums import UserAvatarColor
from uuid import UUID
from core.models import User
from core.utils.validation import utc_datetime
from core.enums import UserStatus
from core.enums import UserMetadataKey
from core.models import UserMetadata
import math


class UserLicenseSchema(Schema):
    #TODO: Better validation
    licenseKey: str
    activationKey: str
    activatedAt: utc_datetime


class UserResponseSchema(Schema):
    id: UUID
    # TODO: Use proper validation
    email: str
    name: str
    profileImagePath: str
    avatarColor: UserAvatarColor
    profileChangedAt: utc_datetime


class UserAdminResponseSchema(UserResponseSchema):
    clusterGroupId: UUID
    storageLabel: str | None
    shouldChangePassword: bool
    isAdmin: bool
    createdAt: utc_datetime
    deletedAt: utc_datetime | None
    updatedAt: utc_datetime
    oauthId: str
    quotaSizeInBytes: int | None
    quotaUsageInBytes: int
    status: UserStatus
    license: UserLicenseSchema | None

def email_to_avatar_color(email: str) -> UserAvatarColor:
    values = list(UserAvatarColor)
    index = sum(ord(c) for c in email) % len(values)
    return values[index]

def map_user(user: User) -> UserResponseSchema:
    return UserResponseSchema(
        id=user.id,
        email=user.email,
        name=user.name,
        profileImagePath=user.profile_image_path,
        avatarColor=email_to_avatar_color(user.email),
        profileChangedAt=user.profile_changed_at,
    )

def map_admin_user(user: User):
    license: UserLicenseSchema | None = None

    user_metadata = UserMetadata.objects.filter(user_id=user.id)
    for metadata in user_metadata:
        if metadata.key == UserMetadataKey.LICENSE:
            license = metadata.value

    return UserAdminResponseSchema(
        **map_user(user).model_dump(),
        clusterGroupId=user.cluster_group.id,
        storageLabel=user.storage_label,
        shouldChangePassword=user.should_change_password,
        isAdmin=user.is_admin,
        createdAt=user.created_at,
        deletedAt=user.deleted_at,
        updatedAt=user.updated_at,
        oauthId=user.oauth_id,
        quotaSizeInBytes=user.quota_size_in_bytes,
        quotaUsageInBytes=user.quota_usage_in_bytes,
        status=user.status,
        license=license,
    )
