# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsJobs(models.Model):
    id = models.UUIDField(primary_key=True)
    sequence = models.BigIntegerField(unique=True)
    name = models.TextField()
    data = models.JSONField()
    repository_id = models.TextField(db_column='repositoryId')
    status = models.TextField()
    outcome = models.JSONField(null=True)
    log_file_path = models.TextField(db_column='logFilePath')
    queued_at = models.DateTimeField(db_column='queuedAt')
    start = models.DateTimeField(null=True)
    end = models.DateTimeField(null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_jobs'
