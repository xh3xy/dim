from core.enums import AssetOrder
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.asset import Asset
from django.db import models
import uuid


class Album(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    album_name = models.CharField(default="Untitled Album")
    # created_at - Inherited
    album_thumbnail_asset = models.ForeignKey(
        Asset,
        models.SET_NULL,
        null=True,
        db_comment="Asset ID to be used as thumbnail",
    )
    # updated_at - Inherited
    description = models.TextField(null=True)
    deleted_at = models.DateTimeField(null=True)
    is_activity_enabled = models.BooleanField(default=True)
    order = models.CharField(choices=AssetOrder.choices, default=AssetOrder.DESC)
    # update_id - Inherited


class AlbumAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    album = models.UUIDField()
    user = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
