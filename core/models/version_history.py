from core.models.mixins import UuidPrimaryMixin
from core.models.mixins import CreatedAtMixin
from dim.config import config
from django.db import models


class VersionHistory(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    # created_at - Inherited
    version = models.CharField()

    class Meta:
        managed = config.db_managed
        db_table = 'version_history'
