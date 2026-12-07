from django.db import models


class AssetStatus(models.TextChoices):
    ACTIVE = 'active'
    TRASHED = 'trashed'
    DELETED = 'deleted'
