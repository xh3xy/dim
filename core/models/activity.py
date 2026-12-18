from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.album_asset import AlbumAsset
from core.models.asset import Asset
from core.models.user import User
from django.db import models
from django.db.models import Q


class Activity(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    # created_at - Inherited
    # updated_at - Inherited
    album = models.ForeignKey(
        AlbumAsset,
        models.CASCADE,
    )
    user = models.ForeignKey(
        User,
        models.CASCADE,
    )
    asset = models.ForeignKey(
        Asset,
        models.CASCADE,
        null=True,
    )
    comment = models.TextField(null=True)
    is_liked = models.BooleanField(default=False)
    # update_id - Inherited

    class Meta:
        constraints = [
            #! TODO: Missing ForeignKeyConstraint class!!
            models.UniqueConstraint(
                fields=("asset", "user", "album"),
                condition=Q(is_liked=True),
                name="activity_like_idx",
            ),
            models.CheckConstraint(
                condition=(
                    Q(comment__isnull=True, is_liked=True)
                    | Q(comment__isnull=False, is_liked=False)
                ),
                name="activity_like_check",
            ),
        ]
