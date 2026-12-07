from core.enums import AssetType
from core.enums import ChecksumAlgorithm
from core.enums import AssetStatus
from core.enums import AssetVisibility
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from dim.config import config
from django.db import models
from django.db.models import Q
import uuid

class Asset(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    owner = models.ForeignKey('User', models.CASCADE, db_column='ownerId')
    type = models.TextField(choices=AssetType.choices)
    original_path = models.CharField(db_column='originalPath')
    file_created_at = models.DateTimeField(db_column='fileCreatedAt')
    file_modified_at = models.DateTimeField(db_column='fileModifiedAt')
    is_favorite = models.BooleanField(default=False, db_column='isFavorite')
    duration = models.IntegerField(blank=True, null=True)
    checksum = models.BinaryField()
    checksum_algorithm = models.CharField(
        choices=ChecksumAlgorithm.choices,
        default=ChecksumAlgorithm.SHA1_FILE,
        db_column='checksumAlgorithm',
    )
    live_photo_video = models.ForeignKey(
        'self', models.SET_NULL, db_column='livePhotoVideoId', blank=True, null=True,
    )
    # updated_at - Inherited
    # created_at - Inherited
    original_filename = models.CharField(db_column='originalFileName')
    thumbhash = models.BinaryField(blank=True, null=True)
    is_offline = models.BooleanField(default=False, db_column='isOffline')
    library = models.ForeignKey(
        'Library', models.CASCADE, db_column='libraryId', blank=True, null=True,
    )
    is_external = models.BooleanField(default=False, db_column='isExternal')
    deleted_at = models.DateTimeField(db_column='deletedAt', blank=True, null=True)
    local_date_time = models.DateTimeField(db_column='localDateTime')
    stack = models.ForeignKey(
        'Stack', models.SET_NULL, db_column='stackId', blank=True, null=True,
    )
    duplicate_id = models.UUIDField(db_column='duplicateId', blank=True, null=True)
    status = models.CharField(choices=AssetStatus.choices, default=AssetStatus.ACTIVE)
    # update_id - Inherited
    visibility = models.CharField(
        choices=AssetVisibility.choices,
        default=AssetVisibility.TIMELINE,
    )
    width = models.IntegerField(blank=True, null=True)
    height = models.IntegerField(blank=True, null=True)
    is_edited = models.BooleanField(default=False, db_column='isEdited')

    class Meta:
        managed = config.db_managed
        db_table = 'asset'
        constraints = [
            models.UniqueConstraint(
                fields=('owner', 'checksum'),
                condition=Q(library__isnull=True),
                name='ASSET_CHECKSUM_CONSTRAINT',
            ),
            models.UniqueConstraint(
                fields=('owner', 'library', 'checksum'),
                condition=Q(library__isnull=False),
                name='asset_owner_library_checksum_idx',
            ),
        ]

class AssetAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_id = models.UUIDField(db_column='assetId')
    owner_id = models.UUIDField(db_column='ownerId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_audit'
