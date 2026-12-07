from dim.config import config
from django.db import models
import uuid

class PartnerAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    shared_by_id = models.UUIDField(db_column='sharedById')
    shared_with_id = models.UUIDField(db_column='sharedWithId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'partner_audit'
