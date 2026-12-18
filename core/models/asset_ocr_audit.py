import uuid

from django.db import models


class AssetOcrAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
