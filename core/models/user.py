from core.enums.user_avatar_color import UserAvatarColor
from core.enums.user_status import UserStatus
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins.update_id import UpdateIdMixin
from core.models.cluster_group import ClusterGroup
from core.utils.storage import detect_media_location
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.utils import timezone

class User(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    email = models.CharField(unique=True)
    password = models.CharField(null=True)
    pin_code = models.CharField(null=True)
    # created_at - Inherited
    profile_image_path = models.CharField(default='')
    is_admin = models.BooleanField(default=False)
    should_change_password = models.BooleanField(default=True)
    avatar_color = models.TextField(choices=UserAvatarColor.choices, null=True)
    deleted_at = models.DateTimeField(null=True)
    oauth_id = models.TextField(default='')
    # updated_at - Inherited
    storage_label = models.CharField(unique=True, null=True)
    name = models.CharField(default='') # TODO: remove default, make nullable, and convert empty spaces to null
    quota_size_in_bytes = models.BigIntegerField(null=True)
    quota_usage_in_bytes = models.BigIntegerField(default=0)
    status = models.CharField(choices=UserStatus.choices, default=UserStatus.ACTIVE)
    profile_changed_at = models.DateTimeField(default=timezone.now)
    # update_id - Inherited
    cluster_group = models.ForeignKey(
        ClusterGroup,
        on_delete=models.DO_NOTHING,
        null=False
    )


@receiver(post_delete, sender=User)
def user_delete_audit(sender, instance, **kwargs):
    from core.models.user_audit import UserAudit

    UserAudit.objects.create(user_id=instance.id)
