from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.album import Album
from core.models.asset import Asset
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
import uuid


class AlbumAsset(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    dim_pk = models.BigAutoField(primary_key=True)
    album = models.ForeignKey(
        Album,
        models.CASCADE,
    )
    asset = models.ForeignKey(
        Asset,
        models.CASCADE,
    )
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited


class AlbumAssetAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    album = models.ForeignKey(
        Album,
        models.CASCADE,
    )
    asset_id = models.UUIDField()
    deleted_at = models.DateTimeField(auto_now_add=True)


@receiver(post_delete, sender=AlbumAsset)
def album_asset__delete__create_audit(sender, instance, **kwargs):
    AlbumAssetAudit.objects.create(
        album_id=instance.album_id,
        asset_id=instance.asset_id,
    )
