from core.enums import WorkflowResult
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.workflow import Workflow
from core.models.workflow_step import WorkflowStep
from dim.config import config
from django.db import models

class WorkflowLog(UuidPrimaryMixin, CreatedAtMixin):
    # id - Inherited
    # created_at - Inherited
    workflow = models.ForeignKey(
        Workflow,
        models.CASCADE,
        db_column='workflowId',
    )
    result = models.CharField(choices=WorkflowResult.choices)
    workflow_step = models.ForeignKey(
        WorkflowStep,
        models.SET_NULL,
        null=True,
        db_column='workflowStepId',
    )
    trigger_data_id = models.UUIDField(null=True, db_column='triggerDataId')
    run_id = models.UUIDField(db_column='runId')

    class Meta:
        managed = config.db_managed
        db_table = 'workflow_log'
