
from dim.config import config
from django.db import models


class SystemMetadata(models.Model):
    key = models.CharField(primary_key=True)
    value = models.JSONField()

    class Meta:
        managed = config.db_managed
        db_table = 'system_metadata'

