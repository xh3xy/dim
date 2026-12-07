from core.enums import AssetFaceSourceType
from core.models.asset import Asset
from core.models.asset import AssetVisibility
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models
from django.db.models import Q
import uuid

class AssetFace(UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    person_group = models.ForeignKey(
        'PersonGroup', models.SET_NULL, db_column='personGroupId', blank=True, null=True,
    )
    image_width = models.IntegerField(default=0, db_column='imageWidth')
    image_height = models.IntegerField(default=0, db_column='imageHeight')
    bounding_box_x1 = models.IntegerField(default=0, db_column='boundingBoxX1')
    bounding_box_y1 = models.IntegerField(default=0, db_column='boundingBoxY1')
    bounding_box_x2 = models.IntegerField(default=0, db_column='boundingBoxX2')
    bounding_box_y2 = models.IntegerField(default=0, db_column='boundingBoxY2')
    source_type = models.CharField(
        choices=AssetFaceSourceType.choices,
        default=AssetFaceSourceType.MACHINE_LEARNING,
        db_column='sourceType',
    )
    deleted_at = models.DateTimeField(db_column='deletedAt', blank=True, null=True)
    # updated_at - Inherited
    # update_id - Inherited
    is_visible = models.BooleanField(default=True, db_column='isVisible')
    owner_id = models.UUIDField(db_column='ownerId')
    asset_visibility = models.CharField(
        choices=AssetVisibility.choices,
        db_column='assetVisibility',
    )
    asset_deleted_at = models.DateTimeField(db_column='assetDeletedAt', blank=True, null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'asset_face'

class AssetFaceAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_face_id = models.UUIDField(db_column='assetFaceId')
    asset_id = models.UUIDField(db_column='assetId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_face_audit'
