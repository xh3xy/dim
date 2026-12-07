# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models


class FutoBackupsLocalMetrics(models.Model):
    repository = models.OneToOneField(
        'FutoBackupsRepositories',
        models.CASCADE,
        primary_key=True,
    )
    size_bytes = models.BigIntegerField()
    last_backup = models.DateTimeField(null=True)
    last_backup_status = models.TextField(null=True)
    last_backup_duration = models.IntegerField(
        null=True
    )
