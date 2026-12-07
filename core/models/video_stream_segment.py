from core.models.video_stream_variant import VideoStreamVariant
from dim.config import config
from django.db import models

class VideoStreamSegment(models.Model):
    pk = models.CompositePrimaryKey('variant_id', 'index')
    variant = models.ForeignKey(
        VideoStreamVariant,
        db_column='variantId',
        on_delete=models.CASCADE,
    )
    index = models.IntegerField()
    duration_us = models.IntegerField(db_column='durationUs')

    class Meta:
        managed = config.db_managed
        db_table = 'video_stream_segment'
