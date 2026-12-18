# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models


class FutoBackupsJobs(models.Model):
    id = models.UUIDField(primary_key=True)
    sequence = models.BigIntegerField(unique=True)
    name = models.TextField()
    data = models.JSONField()
    repository_id = models.TextField()
    status = models.TextField()
    outcome = models.JSONField(null=True)
    log_file_path = models.TextField()
    queued_at = models.DateTimeField()
    start = models.DateTimeField(null=True)
    end = models.DateTimeField(null=True)
