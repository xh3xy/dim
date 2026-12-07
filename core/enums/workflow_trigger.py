from django.db import models


class WorkflowTrigger(models.TextChoices):
    ASSET_CREATE = 'AssetCreate',
    ASSET_METADATA_EXTRACTION = 'AssetMetadataExtraction',
    ASSET_OCR_EXTRACTION = 'AssetOcrExtraction',
    ASSET_TAGGED = 'AssetTagged',
