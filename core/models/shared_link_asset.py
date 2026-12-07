from core.models.asset import Asset
from core.models.shared_link import SharedLink
from django.db import models


class SharedLinkAsset(models.Model):
    pk = models.CompositePrimaryKey('asset_id', 'shared_link_id')
    asset = models.ForeignKey(Asset, models.CASCADE)
    shared_link = models.ForeignKey(
        SharedLink,
        models.CASCADE,
    )
