from core.enums import AssetFaceSourceType
from core.models.asset import Asset
from core.models.asset import AssetVisibility
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from django.db import models
from django.db.models import Q
import uuid


class AssetFace(UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE)
    person_group = models.ForeignKey(
        "PersonGroup",
        models.SET_NULL,
        blank=True,
        null=True,
    )
    image_width = models.IntegerField(default=0)
    image_height = models.IntegerField(default=0)
    bounding_box_x1 = models.IntegerField(default=0)
    bounding_box_y1 = models.IntegerField(default=0)
    bounding_box_x2 = models.IntegerField(default=0)
    bounding_box_y2 = models.IntegerField(default=0)
    source_type = models.CharField(
        choices=AssetFaceSourceType.choices,
        default=AssetFaceSourceType.MACHINE_LEARNING,
    )
    deleted_at = models.DateTimeField(blank=True, null=True)
    # updated_at - Inherited
    # update_id - Inherited
    is_visible = models.BooleanField(default=True)
    owner_id = models.UUIDField()
    asset_visibility = models.CharField(choices=AssetVisibility.choices)
    asset_deleted_at = models.DateTimeField(blank=True, null=True)


class AssetFaceAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_face_id = models.UUIDField()
    asset_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
