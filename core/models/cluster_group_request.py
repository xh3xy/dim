from core.models.cluster_group import ClusterGroup
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.db import models


class ClusterGroupRequest(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    cluster_group = models.ForeignKey(
        ClusterGroup,
        models.CASCADE,
    )
    user = models.ForeignKey(
        User,
        models.CASCADE,
    )
    # created_at - Inherited

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("cluster_group", "user"),
                name="cluster_group_request_cluster_group_id_user_id_key",
            ),
        ]
