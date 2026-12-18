# Auxiliary audit model; retained for database parity.
from core.models.memory import Memory
from django.db import models
import uuid


class MemoryAssetAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    memory = models.ForeignKey(Memory, models.CASCADE)
    asset = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
