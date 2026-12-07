from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from dim.config import config
from django.db import models

class PersonUserRole(models.TextChoices):
    READ = 'read'
    WRITE = 'write'
    ADMIN = 'admin'

class PersonUser(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('person_group_id', 'shared_by_id', 'shared_with_id')
    person_group_id = models.UUIDField(db_column='personGroupId')
    shared_by_id = models.UUIDField(db_column='sharedById')
    shared_with = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='sharedWithId',
    )
    role = models.CharField(choices=PersonUserRole.choices)
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'person_user'
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(shared_by_id=models.F('shared_with_id')),
                name='person_user_sharedBy_sharedWith_chk',
            ),
        ]
