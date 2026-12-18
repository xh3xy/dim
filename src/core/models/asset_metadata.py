from django.db import models

from src.core.models.asset import Asset
from src.core.models.mixins import UpdatedAtMixin, UpdateIdMixin


class AssetMetadata(UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey("asset_id", "key")
    asset = models.ForeignKey(Asset, models.CASCADE)
    key = models.CharField()
    value = models.JSONField()
    # update_id - Inherited
    # updated_at - Inherited
