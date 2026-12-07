from core.enums.user_avatar_color import UserAvatarColor
from core.enums.user_status import UserStatus
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins.update_id import UpdateIdMixin
from core.models.cluster_group import ClusterGroup
from core.utils.storage import detect_media_location
from dim.config import config
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.utils import timezone

class User(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    email = models.CharField(unique=True)
    password = models.CharField(null=True)
    pin_code = models.CharField(null=True, db_column='pinCode')
    # created_at - Inherited
    profile_image_path = models.CharField(default='', db_column='profileImagePath')
    is_admin = models.BooleanField(default=False, db_column='isAdmin')
    should_change_password = models.BooleanField(default=True, db_column='shouldChangePassword')
    avatar_color = models.TextField(choices=UserAvatarColor.choices, null=True, db_column='avatarColor')
    deleted_at = models.DateTimeField(null=True, db_column='deletedAt')
    oauth_id = models.TextField(null=True, db_column='oauthId')
    # updated_at - Inherited
    storage_label = models.CharField(unique=True, null=True, db_column='storageLabel')
    name = models.CharField(default='') # TODO: remove default, make nullable, and convert empty spaces to null
    quota_size_in_bytes = models.BigIntegerField(null=True, db_column='quotaSizeInBytes')
    quota_usage_in_bytes = models.BigIntegerField(default=0, db_column='quotaUsageInBytes')
    status = models.CharField(choices=UserStatus.choices, default=UserStatus.ACTIVE)
    profile_changed_at = models.DateTimeField(default=timezone.now, db_column='profileChangedAt')
    # update_id - Inherited
    cluster_group = models.ForeignKey(
        ClusterGroup,
        on_delete=models.DO_NOTHING,
        null=False,
        db_column='clusterGroupId',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'user'

@receiver(post_delete, sender=User)
def user_delete_audit(sender, instance, **kwargs):
    from core.models.user_audit import UserAudit

    UserAudit.objects.create(user_id=instance.id)
