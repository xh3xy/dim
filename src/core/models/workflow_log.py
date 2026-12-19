from django.db import models

from core.enums import WorkflowResult
from core.models.mixins import CreatedAtMixin, UuidPrimaryMixin
from core.models.workflow import Workflow
from core.models.workflow_step import WorkflowStep


class WorkflowLog(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    # created_at - Inherited
    workflow = models.ForeignKey(
        Workflow,
        models.CASCADE,
    )
    result = models.CharField(choices=WorkflowResult.choices)
    workflow_step = models.ForeignKey(WorkflowStep, models.SET_NULL, null=True)
    trigger_data_id = models.UUIDField(null=True)
    run_id = models.UUIDField()
