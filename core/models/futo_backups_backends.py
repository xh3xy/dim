# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsBackends(models.Model):
    id = models.UUIDField(primary_key=True)
    configuration = models.JSONField()

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_backends'
