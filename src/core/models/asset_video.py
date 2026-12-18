from django.db import models

from src.core.models.asset import Asset


class AssetVideo(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, primary_key=True)
    bitrate = models.IntegerField()
    frame_count = models.IntegerField()
    time_base = models.IntegerField()
    index = models.SmallIntegerField()
    profile = models.SmallIntegerField(blank=True, null=True)
    level = models.SmallIntegerField(blank=True, null=True)
    color_primaries = models.SmallIntegerField()
    color_transfer = models.SmallIntegerField()
    color_matrix = models.SmallIntegerField()
    dv_profile = models.SmallIntegerField(blank=True, null=True)
    dv_level = models.SmallIntegerField(blank=True, null=True)
    dv_bl_signal_compatibility_id = models.SmallIntegerField(blank=True, null=True)
    codec_name = models.TextField()
    format_name = models.TextField()
    format_long_name = models.TextField()
    pixel_format = models.TextField()
