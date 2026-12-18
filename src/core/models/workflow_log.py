from django.db import models

from src.core.enums import WorkflowResult
from src.core.models.mixins import CreatedAtMixin, UuidPrimaryMixin
from src.core.models.workflow import Workflow
from src.core.models.workflow_step import WorkflowStep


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
