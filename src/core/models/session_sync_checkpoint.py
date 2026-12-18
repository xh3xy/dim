from django.db import models

from src.core.models.mixins import CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin
from src.core.models.session import Session


class SessionSyncCheckpoint(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey("session_id", "type")
    session = models.ForeignKey(Session, models.CASCADE)
    type = models.CharField()
    # created_at - Inherited
    # updated_at - Inherited
    ack = models.CharField()
    # update_id - Inherited
