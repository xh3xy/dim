from django.contrib.postgres.fields import ArrayField
from core.models.asset import Asset
from dim.config import config
from django.db import models


class AssetKeyframe(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, db_column='assetId', primary_key=True)
    pts = ArrayField(models.IntegerField())
    acc_duration = ArrayField(models.IntegerField(), db_column='accDuration')
    own_duration = ArrayField(models.IntegerField(), db_column='ownDuration')
    total_duration = models.IntegerField(db_column='totalDuration')
    packet_count = models.IntegerField(db_column='packetCount')
    output_frames = models.IntegerField(db_column='outputFrames')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_keyframe'
