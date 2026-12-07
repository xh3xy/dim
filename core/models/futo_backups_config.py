# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models


class FutoBackupsConfig(models.Model):
    key = models.TextField(primary_key=True)
    value = models.JSONField()
