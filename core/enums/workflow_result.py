from django.db import models


class WorkflowResult(models.TextChoices):
    COMPLETED = 'completed',
    HALTED = 'halted',
    ERROR = 'error',
