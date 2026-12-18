from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.db import models


class Tag(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    user = models.ForeignKey(User, models.CASCADE)
    value = models.CharField()
    # created_at - Inherited
    # updated_at - Inherited
    color = models.CharField(blank=True, null=True)
    parent = models.ForeignKey(
        "self",
        models.CASCADE,
        blank=True,
        null=True,
    )
    # update_id - Inherited

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "value"), name="tag_user_id_value_key"
            ),
        ]
