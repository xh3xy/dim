from django.db import models
import uuid

class UserAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    user_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
