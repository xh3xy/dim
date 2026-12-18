import uuid

from django.db import models


class UuidPrimaryMixin(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True)

    class Meta:
        abstract = True
