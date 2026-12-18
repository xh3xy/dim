import uuid

from django.db import models


class PartnerAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    shared_by_id = models.UUIDField()
    shared_with_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
