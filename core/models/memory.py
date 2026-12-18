from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver


class Memory(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    class Type(models.TextChoices):
        ON_THIS_DAY = "on_this_day", "On this day"
        BIRTHDAY = "birthday", "Birthday"

    # id - Inherited
    # created_at - Inherited
    # updated_at - Inherited
    deleted_at = models.DateTimeField(blank=True, null=True)
    owner = models.ForeignKey(User, models.CASCADE)
    type = models.CharField(choices=Type.choices)
    data = models.JSONField()
    is_saved = models.BooleanField(default=False)
    memory_at = models.DateTimeField()
    seen_at = models.DateTimeField(blank=True, null=True)
    show_at = models.DateTimeField(blank=True, null=True)
    hide_at = models.DateTimeField(blank=True, null=True)
    # update_id - Inherited


@receiver(post_delete, sender=Memory)
def memory__delete__create_audit(sender, instance, **kwargs):
    from core.models.memory_audit import MemoryAudit

    MemoryAudit.objects.create(memory_id=instance.id, user_id=instance.owner_id)
