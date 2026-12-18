from core.enums import AssetType
from core.enums import ChecksumAlgorithm
from core.enums import AssetStatus
from core.enums import AssetVisibility
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from django.db import models
from django.db.models import Q
import uuid


class Asset(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    owner = models.ForeignKey("User", models.CASCADE)
    type = models.TextField(choices=AssetType.choices)
    original_path = models.CharField()
    file_created_at = models.DateTimeField()
    file_modified_at = models.DateTimeField()
    is_favorite = models.BooleanField(default=False)
    duration = models.IntegerField(blank=True, null=True)
    checksum = models.BinaryField()
    checksum_algorithm = models.CharField(
        choices=ChecksumAlgorithm.choices, default=ChecksumAlgorithm.SHA1_FILE
    )
    live_photo_video = models.ForeignKey(
        "self",
        models.SET_NULL,
        blank=True,
        null=True,
    )
    # updated_at - Inherited
    # created_at - Inherited
    original_filename = models.CharField()
    thumbhash = models.BinaryField(blank=True, null=True)
    is_offline = models.BooleanField(default=False)
    library = models.ForeignKey(
        "Library",
        models.CASCADE,
        blank=True,
        null=True,
    )
    is_external = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(blank=True, null=True)
    local_date_time = models.DateTimeField()
    stack = models.ForeignKey(
        "Stack",
        models.SET_NULL,
        blank=True,
        null=True,
    )
    duplicate_id = models.UUIDField(blank=True, null=True)
    status = models.CharField(choices=AssetStatus.choices, default=AssetStatus.ACTIVE)
    # update_id - Inherited
    visibility = models.CharField(
        choices=AssetVisibility.choices,
        default=AssetVisibility.TIMELINE,
    )
    width = models.IntegerField(blank=True, null=True)
    height = models.IntegerField(blank=True, null=True)
    is_edited = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("owner", "checksum"),
                condition=Q(library__isnull=True),
                name="ASSET_CHECKSUM_CONSTRAINT",
            ),
            models.UniqueConstraint(
                fields=("owner", "library", "checksum"),
                condition=Q(library__isnull=False),
                name="asset_owner_library_checksum_idx",
            ),
        ]


class AssetAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_id = models.UUIDField()
    owner_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
