# Auxiliary model: tracks path moves outside core replacement.
import uuid

from django.db import models


class MoveHistory(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True)
    entity = models.UUIDField()
    path_type = models.CharField()
    old_path = models.CharField()
    new_path = models.CharField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("entity", "path_type"), name="UQ_entityId_pathType"
            ),
            models.UniqueConstraint(fields=("new_path",), name="UQ_newPath"),
        ]
