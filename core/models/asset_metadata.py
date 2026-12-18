from core.models.asset import Asset
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from django.db import models


class AssetMetadata(UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey("asset_id", "key")
    asset = models.ForeignKey(Asset, models.CASCADE)
    key = models.CharField()
    value = models.JSONField()
    # update_id - Inherited
    # updated_at - Inherited
