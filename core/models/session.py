from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.db import models

class Session(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    token = models.BinaryField()
    # created_at - Inherited
    # updated_at - Inherited
    expires_at = models.DateTimeField(null=True)
    user = models.ForeignKey(User, models.CASCADE)
    parent = models.ForeignKey(
        'self',
        models.CASCADE,
        null=True
    )
    device_type = models.CharField(default='')
    device_os = models.CharField(default='')
    app_version = models.CharField(null=True)
    # update_id - Inherited
    is_pending_sync_reset = models.BooleanField(default=False)
    pin_expires_at = models.DateTimeField(null=True)
    oauth_sid = models.CharField(null=True)
    oauth_bearer_token = models.CharField(null=True)
