import uuid

from django.db import models

from src.core.models.asset import Asset
from src.core.models.asset_file import AssetFile


class IntegrityReport(models.Model):
    class Type(models.TextChoices):
        UNTRACKED_FILE = "untracked_file", "Untracked file"
        MISSING_FILE = "missing_file", "Missing file"
        CHECKSUM_MISMATCH = "checksum_mismatch", "Checksum mismatch"

    id = models.UUIDField(default=uuid.uuid7, primary_key=True)
    type = models.CharField(choices=Type.choices)
    path = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)
    asset = models.ForeignKey(
        Asset,
        models.CASCADE,
        blank=True,
        null=True,
    )
    file_asset = models.ForeignKey(
        AssetFile,
        models.CASCADE,
        blank=True,
        null=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("type", "path"), name="integrity_report_type_path_key"
            ),
        ]
