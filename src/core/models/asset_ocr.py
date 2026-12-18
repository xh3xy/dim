import uuid

from django.db import models

from src.core.models.asset import Asset
from src.core.models.mixins import UpdatedAtMixin, UpdateIdMixin


class AssetOcr(UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE)
    x1 = models.FloatField()
    y1 = models.FloatField()
    x2 = models.FloatField()
    y2 = models.FloatField()
    x3 = models.FloatField()
    y3 = models.FloatField()
    x4 = models.FloatField()
    y4 = models.FloatField()
    box_score = models.FloatField()
    text_score = models.FloatField()
    text = models.TextField()
    is_visible = models.BooleanField(default=True)
    # update_id - Inherited
    # updated_at - Inherited
