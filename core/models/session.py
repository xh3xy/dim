from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models

class Session(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    token = models.BinaryField()
    # created_at - Inherited
    # updated_at - Inherited
    expires_at = models.DateTimeField(null=True, db_column='expiresAt')
    user = models.ForeignKey(User, models.CASCADE, db_column='userId')
    parent = models.ForeignKey(
        'self',
        models.CASCADE,
        null=True,
        db_column='parentId',
    )
    device_type = models.CharField(default='', db_column='deviceType')
    device_os = models.CharField(default='', db_column='deviceOS')
    app_version = models.CharField(null=True, db_column='appVersion')
    # update_id - Inherited
    is_pending_sync_reset = models.BooleanField(default=False, db_column='isPendingSyncReset')
    pin_expires_at = models.DateTimeField(null=True, db_column='pinExpiresAt')
    oauth_sid = models.CharField(null=True, db_column='oauthSid')
    oauth_bearer_token = models.CharField(null=True, db_column='oauthBearerToken')

    class Meta:
        managed = config.db_managed
        db_table = 'session'
