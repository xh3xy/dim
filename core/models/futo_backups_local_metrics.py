# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsLocalMetrics(models.Model):
    repository = models.OneToOneField(
        'FutoBackupsRepositories',
        models.CASCADE,
        db_column='repositoryId',
        primary_key=True,
    )
    size_bytes = models.BigIntegerField(db_column='sizeBytes')
    last_backup = models.DateTimeField(null=True, db_column='lastBackup')
    last_backup_status = models.TextField(null=True, db_column='lastBackupStatus')
    last_backup_duration = models.IntegerField(
        null=True,
        db_column='lastBackupDuration',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_local_metrics'
