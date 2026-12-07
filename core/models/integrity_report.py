from core.models.asset import Asset
from core.models.asset_file import AssetFile
from dim.config import config
from django.db import models
import uuid


class IntegrityReport(models.Model):
    class Type(models.TextChoices):
        UNTRACKED_FILE = 'untracked_file', 'Untracked file'
        MISSING_FILE = 'missing_file', 'Missing file'
        CHECKSUM_MISMATCH = 'checksum_mismatch', 'Checksum mismatch'

    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    type = models.CharField(choices=Type.choices)
    path = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True, db_column='createdAt')
    asset = models.ForeignKey(
        Asset,
        models.CASCADE,
        db_column='assetId',
        blank=True,
        null=True,
    )
    file_asset = models.ForeignKey(
        AssetFile,
        models.CASCADE,
        db_column='fileAssetId',
        blank=True,
        null=True,
    )

    class Meta:
        managed = config.db_managed
        db_table = 'integrity_report'
        constraints = [
            models.UniqueConstraint(fields=('type', 'path'), name='integrity_report_type_path_key'),
        ]