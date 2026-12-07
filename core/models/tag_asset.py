from core.models.asset import Asset
from core.models.tag import Tag
from dim.config import config
from django.db import models

class TagAsset(models.Model):
    pk = models.CompositePrimaryKey('asset_id', 'tag_id')
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    tag = models.ForeignKey(Tag, models.CASCADE, db_column='tagId')

    class Meta:
        managed = config.db_managed
        db_table = 'tag_asset'
