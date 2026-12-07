from core.enums import AlbumUserRole
from core.models.album import Album, AlbumAudit
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from dim.config import config
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
import uuid

class AlbumUser(UpdateIdMixin, UpdatedAtMixin, CreatedAtMixin):
    pk = models.CompositePrimaryKey('album_id', 'user_id')
    album = models.ForeignKey(
        Album,
        models.CASCADE,
        db_column='albumId',
    )
    user = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='userId',
    )
    role = models.TextField(choices=AlbumUserRole.choices, default=AlbumUserRole.EDITOR)
    create_id = models.UUIDField(default=uuid.uuid7, db_column='createId')
    # created_at - Inherited
    # update_id - Inherited
    # updated_at - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'album_user'
        constraints = [
            models.UniqueConstraint(
                fields=['album'],
                condition=models.Q(role=AlbumUserRole.OWNER),
                name='album_user_unique_owner',
            ),
        ]

class AlbumUserAudit(models.Model):
    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    album_id = models.UUIDField(db_column='albumId')
    user_id = models.UUIDField(db_column='userId')
    deleted_at = models.DateTimeField(auto_now_add=True, db_column='deletedAt')

    class Meta:
        managed = config.db_managed
        db_table = 'album_user_audit'

@receiver(post_delete, sender=AlbumUser)
def album_user__delete__create_audit(sender, instance, **kwargs):
    AlbumAudit.objects.create(
        album=instance.album_id,
        user=instance.user_id,
    )
    AlbumUserAudit.objects.create(
        album_id=instance.album_id,
        user_id=instance.user_id,
    )

@receiver(post_delete, sender=AlbumUser)
def album_user__delete__remove_album_without_owner(sender, instance, **kwargs):
    has_owner = AlbumUser.objects.filter(
        album_id=instance.album_id,
        role=AlbumUserRole.OWNER,
    ).exists()

    if not has_owner:
        Album.objects.filter(pk=instance.album_id).delete()
