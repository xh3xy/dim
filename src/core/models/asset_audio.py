from django.db import models

from src.core.models.asset import Asset


class AssetAudio(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, primary_key=True)
    bitrate = models.IntegerField()
    index = models.SmallIntegerField()
    profile = models.SmallIntegerField(blank=True, null=True)
    codec_name = models.TextField()
