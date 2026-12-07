# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from core.models.futo_backups_repositories import FutoBackupsRepositories
from dim.config import config
from django.db import models


class FutoBackupsRepositorySchedule(models.Model):
    pk = models.CompositePrimaryKey('schedule_id', 'repository_id')
    schedule = models.ForeignKey(
        'FutoBackupsSchedule',
        models.CASCADE,
        db_column='scheduleId',
    )
    repository = models.ForeignKey(
        FutoBackupsRepositories,
        models.CASCADE,
        db_column='repositoryId',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_repository_schedule'
