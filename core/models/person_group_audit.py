import uuid

from django.db import models


class PersonGroupAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    person_group_id = models.UUIDField()
    cluster_group_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)
