# Auxiliary model: tracks path moves outside core replacement.
from dim.config import config
from django.db import models
import uuid


class MoveHistory(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True)
    entity = models.UUIDField(db_column='entityId')
    path_type = models.CharField(db_column='pathType')
    old_path = models.CharField(db_column='oldPath')
    new_path = models.CharField(db_column='newPath')

    class Meta:
        managed = config.db_managed
        db_table = 'move_history'
        constraints = [
            models.UniqueConstraint(fields=('entity', 'path_type'), name='UQ_entityId_pathType'),
            models.UniqueConstraint(fields=('new_path',), name='UQ_newPath'),
        ]

