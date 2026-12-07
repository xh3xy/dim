# Auxiliary audit model; retained for database parity.
from core.models.memory import Memory
from dim.config import config
from django.db import models
import uuid

class MemoryAssetAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    memory = models.ForeignKey(Memory, models.CASCADE, db_column='memoryId')
    asset = models.UUIDField(db_column='assetId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'memory_asset_audit'
