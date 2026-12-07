from core.models.asset import Asset
from dim.config import config
from django.db import models


class AssetJobStatus(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, db_column='assetId', primary_key=True)
    faces_recognized_at = models.DateTimeField(db_column='facesRecognizedAt', blank=True, null=True)
    metadata_extracted_at = models.DateTimeField(db_column='metadataExtractedAt', blank=True, null=True)
    duplicates_detected_at = models.DateTimeField(db_column='duplicatesDetectedAt', blank=True, null=True)
    ocr_at = models.DateTimeField(db_column='ocrAt', blank=True, null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'asset_job_status'
