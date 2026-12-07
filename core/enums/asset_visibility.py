from django.db import models


class AssetVisibility(models.TextChoices):
    ARCHIVE = 'archive'
    TIMELINE = 'timeline'
    HIDDEN = 'hidden'
    LOCKED = 'locked'
