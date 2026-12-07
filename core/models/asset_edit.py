
from core.models.asset import Asset
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models
import uuid

class AssetEdit(UpdatedAtMixin, UpdateIdMixin):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    action = models.CharField()
    parameters = models.JSONField()
    sequence = models.IntegerField()
    # updated_at - Inherited
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'asset_edit'
        constraints = [
            models.UniqueConstraint(fields=('asset', 'sequence'), name='asset_edit_assetId_sequence_uniq'),
        ]

class AssetEditAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    edit_id = models.UUIDField(db_column='editId')
    asset_id = models.UUIDField(db_column='assetId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'asset_edit_audit'
