from django.contrib.postgres.fields import ArrayField
from django.db import models

from src.core.models.asset import Asset


class AssetKeyframe(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, primary_key=True)
    pts = ArrayField(models.IntegerField())
    acc_duration = ArrayField(models.IntegerField())
    own_duration = ArrayField(models.IntegerField())
    total_duration = models.IntegerField()
    packet_count = models.IntegerField()
    output_frames = models.IntegerField()
