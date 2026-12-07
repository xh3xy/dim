from core.enums.db_enums import DBVideoCodec
from core.models.mixins import UuidPrimaryMixin, CreatedAtMixin
from core.models.video_stream_session import VideoStreamSession
from dim.config import config
from django.db import models

class VideoStreamVariant(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    session = models.ForeignKey(
        VideoStreamSession,
        on_delete=models.CASCADE,
        db_column='sessionId',
    )
    # created_at - Inherited
    bitrate = models.IntegerField()
    codec = models.TextField(choices=DBVideoCodec.choices)
    resolution = models.SmallIntegerField()

    class Meta:
        managed = config.db_managed
        db_table = 'video_stream_variant'
        constraints = [
            models.UniqueConstraint(
                fields=('session', 'bitrate', 'resolution', 'codec'),
                name='video_stream_variant_sessionId_bitrate_resolution_codec_idx',
            ),
        ]
