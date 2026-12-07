from django.db import models
import uuid


class UuidPrimaryMixin(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True)

    class Meta:
        abstract = True
