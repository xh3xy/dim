# Auxiliary audit model; retained for database parity.
from dim.config import config
from django.db import models
import uuid

class MemoryAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    memory = models.UUIDField(db_column='memoryId')
    user = models.UUIDField(db_column='userId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'memory_audit'
