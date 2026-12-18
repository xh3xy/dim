from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.contrib.postgres.fields import ArrayField
from django.db import models


class Passkey(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    name = models.CharField(null=True)
    credential_id = models.CharField(unique=True)
    public_key = models.BinaryField()
    counter = models.BigIntegerField(default=0)
    transports = ArrayField(models.CharField())
    backed_up = models.BooleanField(default=False)
    device_type = models.CharField()
    user = models.ForeignKey(User, models.CASCADE)
    # created_at - Inherited
    # updated_at - Inherited
    used_at = models.DateTimeField(null=True)
    # update_id - Inherited
