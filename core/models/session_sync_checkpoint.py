from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.session import Session
from dim.config import config
from django.db import models

class SessionSyncCheckpoint(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('session_id', 'type')
    session = models.ForeignKey(Session, models.CASCADE, db_column='sessionId')
    type = models.CharField()
    # created_at - Inherited
    # updated_at - Inherited
    ack = models.CharField()
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'session_sync_checkpoint'
