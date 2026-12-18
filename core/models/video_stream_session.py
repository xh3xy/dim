from core.models.mixins import UuidPrimaryMixin, CreatedAtMixin
from core.models.asset import Asset
from django.db import models


class VideoStreamSession(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
    )
    expires_at = models.DateTimeField()
    # created_at - Inherited
