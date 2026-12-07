from core.models.asset import Asset
from core.models.shared_link import SharedLink
from dim.config import config
from django.db import models


class SharedLinkAsset(models.Model):
    pk = models.CompositePrimaryKey('asset_id', 'shared_link_id')
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    shared_link = models.ForeignKey(
        SharedLink,
        models.CASCADE,
        db_column='sharedLinkId',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'shared_link_asset'
