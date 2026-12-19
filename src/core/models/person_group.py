import uuid

from django.db import models

from core.models.cluster_group import ClusterGroup
from core.models.mixins import (
    CreatedAtMixin,
    UpdatedAtMixin,
    UpdateIdMixin,
    UuidPrimaryMixin,
)


class PersonGroup(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    cluster_group = models.ForeignKey(
        ClusterGroup,
        models.CASCADE,
    )
    # created_at - Inherited
    create_id = models.UUIDField(default=uuid.uuid7)
    # updated_at - Inherited
    # update_id - Inherited
