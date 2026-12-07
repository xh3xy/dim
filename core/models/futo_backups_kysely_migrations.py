# Auxiliary Futo Backups Kysely migration metadata; not required for core Immich replacement.
from django.db import models


class FutoBackupsKyselyMigrations(models.Model):
    name = models.CharField(primary_key=True, max_length=255)
    timestamp = models.CharField(max_length=255)
