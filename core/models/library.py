from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.contrib.postgres.fields import ArrayField
from django.db import models

class Library(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    name = models.CharField()
    owner = models.ForeignKey(User, models.CASCADE, db_column='ownerId')
    import_paths = ArrayField(models.TextField(), db_column='importPaths')
    exclusion_patterns = ArrayField(models.TextField(), db_column='exclusionPatterns')
    # created_at - Inherited
    # updated_at - Inherited
    deleted_at = models.DateTimeField(null=True, db_column='deletedAt')
    refreshed_at = models.DateTimeField(null=True, db_column='refreshedAt')
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'library'
