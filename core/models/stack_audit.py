# Auxiliary audit model; retained for database parity.
from django.db import models
import uuid


class StackAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    stack = models.UUIDField()
    user = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
