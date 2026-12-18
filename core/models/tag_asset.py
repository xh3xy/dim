from core.models.asset import Asset
from core.models.tag import Tag
from django.db import models


class TagAsset(models.Model):
    pk = models.CompositePrimaryKey("asset_id", "tag_id")
    asset = models.ForeignKey(Asset, models.CASCADE)
    tag = models.ForeignKey(Tag, models.CASCADE)
