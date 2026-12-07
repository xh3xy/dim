from core.models.cluster_group import ClusterGroup
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from dim.config import config
from django.db import models
import uuid

class PersonGroup(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    cluster_group = models.ForeignKey(
        ClusterGroup,
        models.CASCADE,
        db_column='clusterGroupId',
    )
    # created_at - Inherited
    create_id = models.UUIDField(default=uuid.uuid7, db_column='createId')
    # updated_at - Inherited
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'person_group'
