import uuid

from django.db import models


class UserMetadataAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    user_id = models.UUIDField()
    key = models.CharField()
    deleted_at = models.DateTimeField(auto_now_add=True)
