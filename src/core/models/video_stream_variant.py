from django.db import models

from core.enums.db_enums import DBVideoCodec
from core.models.mixins import CreatedAtMixin, UuidPrimaryMixin
from core.models.video_stream_session import VideoStreamSession


class VideoStreamVariant(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    session = models.ForeignKey(
        VideoStreamSession,
        on_delete=models.CASCADE,
    )
    # created_at - Inherited
    bitrate = models.IntegerField()
    codec = models.TextField(choices=DBVideoCodec.choices)
    resolution = models.SmallIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("session", "bitrate", "resolution", "codec"),
                name="video_stream_variant_sessionId_bitrate_resolution_codec_idx",
            ),
        ]
