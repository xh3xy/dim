from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from src.core.models.asset import Asset
from src.core.models.mixins import (
    CreatedAtMixin,
    UpdatedAtMixin,
    UpdateIdMixin,
    UuidPrimaryMixin,
)
from src.core.models.user import User


class Stack(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited
    primary_asset = models.OneToOneField(
        Asset,
        models.DO_NOTHING,
        related_name="+",
    )
    owner = models.ForeignKey(User, models.CASCADE)


@receiver(post_delete, sender=Stack)
def stack__delete__create_audit(sender, instance, **kwargs):
    from src.core.models.stack_audit import StackAudit

    StackAudit.objects.create(stack_id=instance.id, user_id=instance.owner_id)
