from dim.config import config
from django.db import models
import uuid

class PersonGroupAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    person_group_id = models.UUIDField(db_column='personGroupId')
    cluster_group_id = models.UUIDField(db_column='clusterGroupId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'person_group_audit'
