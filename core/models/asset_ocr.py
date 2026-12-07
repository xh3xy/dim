from core.models.asset import Asset
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models
import uuid

class AssetOcr(UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    x1 = models.FloatField()
    y1 = models.FloatField()
    x2 = models.FloatField()
    y2 = models.FloatField()
    x3 = models.FloatField()
    y3 = models.FloatField()
    x4 = models.FloatField()
    y4 = models.FloatField()
    box_score = models.FloatField(db_column='boxScore')
    text_score = models.FloatField(db_column='textScore')
    text = models.TextField()
    is_visible = models.BooleanField(default=True, db_column='isVisible')
    # update_id - Inherited
    # updated_at - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'asset_ocr'
