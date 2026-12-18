from django.db import models

from src.core.models.mixins import (
    CreatedAtMixin,
    UpdatedAtMixin,
    UpdateIdMixin,
    UuidPrimaryMixin,
)


class ClusterGroup(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    name = models.CharField(blank=True, null=True)
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited
