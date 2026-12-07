from django.db import models


class AssetFaceSourceType(models.TextChoices):
    MACHINE_LEARNING = 'machine-learning'
    EXIF = 'exif'
    MANUAL = 'manual'
