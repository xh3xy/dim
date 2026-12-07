# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsSchedule(models.Model):
    id = models.UUIDField(primary_key=True)
    name = models.TextField()
    paused = models.BooleanField()
    cron = models.TextField()
    ordering = models.TextField()
    last_run = models.DateTimeField(null=True, db_column='lastRun')
    last_finished = models.DateTimeField(null=True, db_column='lastFinished')

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_schedule'
