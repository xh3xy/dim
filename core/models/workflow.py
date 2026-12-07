from core.enums import WorkflowTrigger
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models

class Workflow(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    owner = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='ownerId',
    )
    trigger = models.CharField(choices=WorkflowTrigger.choices)
    name = models.CharField(null=True)
    description = models.CharField(null=True)
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited
    enabled = models.BooleanField(default=True)
    logging = models.BooleanField(default=False)

    class Meta:
        managed = config.db_managed
        db_table = 'workflow'
