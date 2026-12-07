# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from django.db import models


class FutoBackupsRepositories(models.Model):
    id = models.UUIDField(primary_key=True)
    remote_id = models.TextField()
    backend = models.ForeignKey(
        'FutoBackupsBackends',
        models.DO_NOTHING
    )
    retention_policy = models.JSONField(null=True)
    site_code = models.TextField(null=True)
    storage_cluster_code = models.TextField(
        null=True
    )
