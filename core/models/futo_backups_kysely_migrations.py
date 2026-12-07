# Auxiliary Futo Backups Kysely migration metadata; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsKyselyMigrations(models.Model):
    name = models.CharField(primary_key=True, max_length=255)
    timestamp = models.CharField(max_length=255)

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_kysely_migrations'
