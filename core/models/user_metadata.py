from core.models.user import User
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver


# TODO: Better validation?
def validate_user_metadata_value(value):
    if not isinstance(value, dict):
        raise ValidationError("Value must be a JSON object")


class UserMetadata(UpdateIdMixin, UpdatedAtMixin):
    pk = models.CompositePrimaryKey("user_id", "key")
    user = models.ForeignKey(
        User,
        models.CASCADE,
        related_name="metadata",
    )
    key = models.CharField()
    value = models.JSONField(validators=[validate_user_metadata_value])
    # update_id - Inherited
    # updated_at - Inherited


@receiver(post_delete, sender=UserMetadata)
def user_metadata_delete_audit(sender, instance, **kwargs):
    from core.models.user_metadata_audit import UserMetadataAudit

    UserMetadataAudit.objects.create(user_id=instance.user_id, key=instance.key)
