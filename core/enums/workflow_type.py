from django.db import models


class WorkflowType(models.TextChoices):
    ASSET_V1 = 'AssetV1',
    # ASSET_PERSON_V1 = 'AssetPersonV1'
