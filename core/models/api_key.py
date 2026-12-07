from core.enums import Permission
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.contrib.postgres.fields import ArrayField
from django.db import models

class ApiKey(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    name = models.CharField()
    key = models.BinaryField()
    user = models.ForeignKey(User, models.CASCADE, db_column='userId')
    # created_at - Inherited
    # updated_at - Inherited
    permissions = ArrayField(models.CharField(choices=Permission.choices))
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'api_key'
