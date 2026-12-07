from core.models.asset import Asset
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models
import uuid

class AssetFileType(models.TextChoices):
    FULL_SIZE = 'fullsize'
    PREVIEW = 'preview'
    THUMBNAIL = 'thumbnail'
    SIDECAR = 'sidecar'
    ENCODED_VIDEO = 'encoded_video'

class AssetFile(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    # created_at - Inherited
    # updated_at - Inherited
    type = models.CharField(choices=AssetFileType.choices)
    path = models.CharField()
    # update_id - Inherited
    is_edited = models.BooleanField(default=False, db_column='isEdited')
    is_progressive = models.BooleanField(default=False, db_column='isProgressive')
    is_transparent = models.BooleanField(default=False, db_column='isTransparent')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_file'
        constraints = [
            models.UniqueConstraint(
                fields=('asset', 'type', 'is_edited'),
                name='asset_file_assetId_type_isEdited_uniq',
            ),
        ]
