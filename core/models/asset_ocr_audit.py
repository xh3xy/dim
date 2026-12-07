from dim.config import config
from django.db import models
import uuid

class AssetOcrAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_id = models.UUIDField(db_column='assetId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_ocr_audit'
