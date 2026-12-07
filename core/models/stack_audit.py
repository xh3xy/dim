# Auxiliary audit model; retained for database parity.
from dim.config import config
from django.db import models
import uuid

class StackAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    stack = models.UUIDField(db_column='stackId')
    user = models.UUIDField(db_column='userId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'stack_audit'

