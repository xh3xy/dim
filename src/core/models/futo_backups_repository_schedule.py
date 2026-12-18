# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models

from src.core.models.futo_backups_repositories import FutoBackupsRepositories


class FutoBackupsRepositorySchedule(models.Model):
    pk = models.CompositePrimaryKey("schedule_id", "repository_id")
    schedule = models.ForeignKey(
        "FutoBackupsSchedule",
        models.CASCADE,
    )
    repository = models.ForeignKey(
        FutoBackupsRepositories,
        models.CASCADE,
    )
