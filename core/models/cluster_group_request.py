from core.models.cluster_group import ClusterGroup
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models


class ClusterGroupRequest(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    cluster_group = models.ForeignKey(
        ClusterGroup,
        models.CASCADE,
        db_column='clusterGroupId',
    )
    user = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='userId',
    )
    # created_at - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'cluster_group_request'
        constraints = [
            models.UniqueConstraint(
                fields=('cluster_group', 'user'),
                name='cluster_group_request_cluster_group_id_user_id_key',
            ),
        ]