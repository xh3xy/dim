from core.models.asset import Asset
from core.models.memory import Memory
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

class MemoryAsset(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('memory_id', 'asset_id')
    memory = models.ForeignKey(Memory, models.CASCADE, db_column='memoriesId')
    asset = models.ForeignKey(Asset, models.CASCADE, db_column='assetId')
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'memory_asset'

@receiver(post_delete, sender=MemoryAsset)
def memory_asset__delete__create_audit(sender, instance, **kwargs):
    if Memory.objects.filter(id=instance.memory_id).exists():
        from core.models.memory_asset_audit import MemoryAssetAudit
        MemoryAssetAudit.objects.create(memory_id=instance.memory_id, asset_id=instance.asset_id)
