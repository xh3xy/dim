# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsIntegrationsImmichConfig(models.Model):
    repository = models.OneToOneField(
        'FutoBackupsRepositories',
        models.CASCADE,
        db_column='repositoryId',
        primary_key=True,
    )
    schedule = models.ForeignKey(
        'FutoBackupsSchedule',
        models.DO_NOTHING,
        db_column='scheduleId',
    )
    configuration = models.JSONField()

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_integrations_immich_config'
