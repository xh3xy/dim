from django.db import models

from src.core.models.mixins import CreatedAtMixin, UuidPrimaryMixin


class VersionHistory(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    # created_at - Inherited
    version = models.CharField()
