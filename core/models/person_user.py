from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from django.db import models


class PersonUserRole(models.TextChoices):
    READ = "read"
    WRITE = "write"
    ADMIN = "admin"


class PersonUser(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey("person_group_id", "shared_by_id", "shared_with_id")
    person_group_id = models.UUIDField()
    shared_by_id = models.UUIDField()
    shared_with = models.ForeignKey(
        User,
        models.CASCADE,
    )
    role = models.CharField(choices=PersonUserRole.choices)
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(shared_by_id=models.F("shared_with_id")),
                name="person_user_sharedBy_sharedWith_chk",
            ),
        ]
