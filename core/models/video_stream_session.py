from core.models.mixins import UuidPrimaryMixin, CreatedAtMixin
from core.models.asset import Asset
from dim.config import config
from django.db import models

class VideoStreamSession(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
        db_column='assetId',
    )
    expires_at = models.DateTimeField(db_column='expiresAt')
    # created_at - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'video_stream_session'
