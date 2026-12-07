from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from dim.config import config
from django.db import models
import uuid

class Partner(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('shared_by_id', 'shared_with_id')
    shared_by = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='sharedById',
        related_name='partners_shared_by',
    )
    shared_with = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='sharedWithId',
        related_name='partners_shared_with',
    )
    # created_at - Inherited
    create_id = models.UUIDField(default=uuid.uuid7, db_column='createId')
    # updated_at - Inherited
    in_timeline = models.BooleanField(default=False, db_column='inTimeline')
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'partner'
