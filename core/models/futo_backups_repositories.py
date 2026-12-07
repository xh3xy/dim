# Auxiliary Futo Backups integration table; not required for core Immich replacement.
from dim.config import config
from django.db import models


class FutoBackupsRepositories(models.Model):
    id = models.UUIDField(primary_key=True)
    remote_id = models.TextField(db_column='remoteId')
    backend = models.ForeignKey(
        'FutoBackupsBackends',
        models.DO_NOTHING,
        db_column='backendId',
    )
    retention_policy = models.JSONField(null=True, db_column='retentionPolicy')
    site_code = models.TextField(null=True, db_column='siteCode')
    storage_cluster_code = models.TextField(
        null=True,
        db_column='storageClusterCode',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'futo_backups_repositories'
