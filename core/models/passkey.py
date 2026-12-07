from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.contrib.postgres.fields import ArrayField
from django.db import models

class Passkey(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    name = models.CharField(null=True)
    credential_id = models.CharField(unique=True, db_column='credentialId')
    public_key = models.BinaryField(db_column='publicKey')
    counter = models.BigIntegerField(default=0)
    transports = ArrayField(models.CharField())
    backed_up = models.BooleanField(default=False, db_column='backedUp')
    device_type = models.CharField(db_column='deviceType')
    user = models.ForeignKey(User, models.CASCADE, db_column='userId')
    # created_at - Inherited
    # updated_at - Inherited
    used_at = models.DateTimeField(null=True, db_column='usedAt')
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'passkey'
