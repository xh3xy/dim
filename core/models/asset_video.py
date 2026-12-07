from core.models.asset import Asset
from dim.config import config
from django.db import models


class AssetVideo(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, db_column='assetId', primary_key=True)
    bitrate = models.IntegerField()
    frame_count = models.IntegerField(db_column='frameCount')
    time_base = models.IntegerField(db_column='timeBase')
    index = models.SmallIntegerField()
    profile = models.SmallIntegerField(blank=True, null=True)
    level = models.SmallIntegerField(blank=True, null=True)
    color_primaries = models.SmallIntegerField(db_column='colorPrimaries')
    color_transfer = models.SmallIntegerField(db_column='colorTransfer')
    color_matrix = models.SmallIntegerField(db_column='colorMatrix')
    dv_profile = models.SmallIntegerField(db_column='dvProfile', blank=True, null=True)
    dv_level = models.SmallIntegerField(db_column='dvLevel', blank=True, null=True)
    dv_bl_signal_compatibility_id = models.SmallIntegerField(
        db_column='dvBlSignalCompatibilityId', blank=True, null=True,
    )
    codec_name = models.TextField(db_column='codecName')
    format_name = models.TextField(db_column='formatName')
    format_long_name = models.TextField(db_column='formatLongName')
    pixel_format = models.TextField(db_column='pixelFormat')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_video'