from django.db import models

from src.core.models.video_stream_variant import VideoStreamVariant


class VideoStreamSegment(models.Model):
    pk = models.CompositePrimaryKey("variant_id", "index")
    variant = models.ForeignKey(
        VideoStreamVariant,
        on_delete=models.CASCADE,
    )
    index = models.IntegerField()
    duration_us = models.IntegerField()
