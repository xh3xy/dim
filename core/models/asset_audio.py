from core.models.asset import Asset
from dim.config import config
from django.db import models


class AssetAudio(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, db_column='assetId', primary_key=True)
    bitrate = models.IntegerField()
    index = models.SmallIntegerField()
    profile = models.SmallIntegerField(blank=True, null=True)
    codec_name = models.TextField(db_column='codecName')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_audio'
