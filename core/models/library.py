from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.contrib.postgres.fields import ArrayField
from django.db import models


class Library(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    name = models.CharField()
    owner = models.ForeignKey(User, models.CASCADE)
    import_paths = ArrayField(models.TextField())
    exclusion_patterns = ArrayField(models.TextField())
    # created_at - Inherited
    # updated_at - Inherited
    deleted_at = models.DateTimeField(null=True)
    refreshed_at = models.DateTimeField(null=True)
    # update_id - Inherited
