from django.db import models

from core.models.asset import Asset
from core.models.mixins import CreatedAtMixin, UuidPrimaryMixin


class VideoStreamSession(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
    )
    expires_at = models.DateTimeField()
    # created_at - Inherited
