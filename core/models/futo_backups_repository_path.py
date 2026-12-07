# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from core.models.futo_backups_repositories import FutoBackupsRepositories
from dim.config import config
from django.db import models


class FutoBackupsRepositoryPath(models.Model):
    pk = models.CompositePrimaryKey('repository_id', 'path')
    repository = models.ForeignKey(
        FutoBackupsRepositories,
        models.CASCADE,
        db_column='repositoryId',
    )
    path = models.TextField()

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_repository_path'
