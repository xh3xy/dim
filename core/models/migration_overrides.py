# Auxiliary model: stores migration implementation overrides.
from dim.config import config
from django.db import models


class MigrationOverrides(models.Model):
    name = models.CharField(primary_key=True)
    value = models.JSONField()

    class Meta:
        managed = config.db_managed
        db_table = 'migration_overrides'
