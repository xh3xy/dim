from django.core.exceptions import ValidationError
from django.db import models

from src.core.models.mixins import UuidPrimaryMixin
from src.core.models.plugin_method import PluginMethod
from src.core.models.workflow import Workflow


# TODO: Better validation?
def validate_workflow_step_config(value):
    if not isinstance(value, dict):
        raise ValidationError("Config must be a JSON object")


class WorkflowStep(UuidPrimaryMixin):
    # id - Inherited
    enabled = models.BooleanField(default=True)
    workflow = models.ForeignKey(
        Workflow,
        models.CASCADE,
    )
    plugin_method = models.ForeignKey(
        PluginMethod,
        models.CASCADE,
    )
    config = models.JSONField(null=True, validators=[validate_workflow_step_config])
    order = models.IntegerField()
