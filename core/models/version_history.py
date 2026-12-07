from core.models.mixins import UuidPrimaryMixin
from core.models.mixins import CreatedAtMixin
from django.db import models


class VersionHistory(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    # created_at - Inherited
    version = models.CharField()
