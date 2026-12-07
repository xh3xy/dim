from core.enums import AssetOrder
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.asset import Asset
from dim.config import config
from django.db import models
import uuid

class Album(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    album_name = models.CharField(default='Untitled Album', db_column='albumName')
    # created_at - Inherited
    album_thumbnail_asset = models.ForeignKey(
        Asset,
        models.SET_NULL,
        db_column='albumThumbnailAssetId',
        null=True,
        db_comment='Asset ID to be used as thumbnail',
    )
    # updated_at - Inherited
    description = models.TextField(null=True)
    deleted_at = models.DateTimeField(db_column='deletedAt', null=True)
    is_activity_enabled = models.BooleanField(default=True, db_column='isActivityEnabled')
    order = models.CharField(choices=AssetOrder.choices, default=AssetOrder.DESC)
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'album'

class AlbumAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    album = models.UUIDField(db_column='albumId')
    user = models.UUIDField(db_column='userId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'album_audit'
