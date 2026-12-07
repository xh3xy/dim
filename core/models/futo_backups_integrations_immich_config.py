# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models


class FutoBackupsIntegrationsImmichConfig(models.Model):
    repository = models.OneToOneField(
        'FutoBackupsRepositories',
        models.CASCADE,
        primary_key=True,
    )
    schedule = models.ForeignKey(
        'FutoBackupsSchedule',
        models.DO_NOTHING
    )
    configuration = models.JSONField()
