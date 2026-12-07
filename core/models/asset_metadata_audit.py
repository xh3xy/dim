from dim.config import config
from django.db import models
import uuid

class AssetMetadataAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_id = models.UUIDField(db_column='assetId')
    key = models.CharField()
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_metadata_audit'
