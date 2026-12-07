from core.models.mixins import UuidPrimaryMixin
from core.models.plugin_method import PluginMethod
from core.models.workflow import Workflow
from dim.config import config
from django.core.exceptions import ValidationError
from django.db import models

#TODO: Better validation?
def validate_workflow_step_config(value):
    if not isinstance(value, dict):
        raise ValidationError('Config must be a JSON object')

class WorkflowStep(UuidPrimaryMixin):
    # id - Inherited
    enabled = models.BooleanField(default=True)
    workflow = models.ForeignKey(
        Workflow,
        models.CASCADE,
        db_column='workflowId',
    )
    plugin_method = models.ForeignKey(
        PluginMethod,
        models.CASCADE,
        db_column='pluginMethodId',
    )
    config = models.JSONField(null=True, validators=[validate_workflow_step_config])
    order = models.IntegerField()

    class Meta:
        managed = config.db_managed
        db_table = 'workflow_step'
