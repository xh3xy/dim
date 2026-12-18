from django.db import models

from src.core.models.asset import Asset


class AssetJobStatus(models.Model):
    asset = models.OneToOneField(Asset, models.CASCADE, primary_key=True)
    faces_recognized_at = models.DateTimeField(blank=True, null=True)
    metadata_extracted_at = models.DateTimeField(blank=True, null=True)
    duplicates_detected_at = models.DateTimeField(blank=True, null=True)
    ocr_at = models.DateTimeField(blank=True, null=True)
