from django.db import models

from core.enums import WorkflowTrigger
from core.models.mixins import (
    CreatedAtMixin,
    UpdatedAtMixin,
    UpdateIdMixin,
    UuidPrimaryMixin,
)
from core.models.user import User


class Workflow(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    # id - Inherited
    owner = models.ForeignKey(
        User,
        models.CASCADE,
    )
    trigger = models.CharField(choices=WorkflowTrigger.choices)
    name = models.CharField(null=True)
    description = models.CharField(null=True)
    # created_at - Inherited
    # updated_at - Inherited
    # update_id - Inherited
    enabled = models.BooleanField(default=True)
    logging = models.BooleanField(default=False)
