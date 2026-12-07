from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models

class Notification(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    class Level(models.TextChoices):
        SUCCESS = 'success', 'Success'
        ERROR = 'error', 'Error'
        WARNING = 'warning', 'Warning'
        INFO = 'info', 'Info'

    class Type(models.TextChoices):
        JOB_FAILED = 'JobFailed', 'Job failed'
        BACKUP_FAILED = 'BackupFailed', 'Backup failed'
        SYSTEM_MESSAGE = 'SystemMessage', 'System message'
        ALBUM_INVITE = 'AlbumInvite', 'Album invite'
        ALBUM_UPDATE = 'AlbumUpdate', 'Album update'
        CLUSTER_GROUP_REQUEST = 'ClusterGroupRequest', 'Cluster group request'
        CUSTOM = 'Custom', 'Custom'

    # id - Inherited
    # created_at - Inherited
    # updated_at - Inherited
    deleted_at = models.DateTimeField(db_column='deletedAt', blank=True, null=True)
    # update_id - Inherited
    user = models.ForeignKey(User, models.CASCADE, db_column='userId', blank=True, null=True)
    level = models.CharField(choices=Level.choices, default=Level.INFO)
    type = models.CharField(default='info')
    data = models.JSONField(blank=True, null=True)
    title = models.CharField()
    description = models.TextField(blank=True, null=True)
    read_at = models.DateTimeField(db_column='readAt', blank=True, null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'notification'
