from core.models.asset import Asset
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

class Stack(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited
    primary_asset = models.OneToOneField(
        Asset,
        models.DO_NOTHING,
        db_column='primaryAssetId',
        related_name='+',
    )
    owner = models.ForeignKey(User, models.CASCADE, db_column='ownerId')

    class Meta:
        managed = config.db_managed
        db_table = 'stack'

@receiver(post_delete, sender=Stack)
def stack__delete__create_audit(sender, instance, **kwargs):
    from core.models.stack_audit import StackAudit
    StackAudit.objects.create(stack_id=instance.id, user_id=instance.owner_id)
