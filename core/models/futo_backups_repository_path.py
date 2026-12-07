# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from core.models.futo_backups_repositories import FutoBackupsRepositories
from django.db import models


class FutoBackupsRepositoryPath(models.Model):
    pk = models.CompositePrimaryKey('repository_id', 'path')
    repository = models.ForeignKey(
        FutoBackupsRepositories,
        models.CASCADE,
    )
    path = models.TextField()
