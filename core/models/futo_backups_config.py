# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsConfig(models.Model):
    key = models.TextField(primary_key=True)
    value = models.JSONField()

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_config'
