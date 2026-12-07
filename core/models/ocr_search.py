from core.models.asset import Asset
from django.db import models


class OcrSearch(models.Model):
    asset = models.OneToOneField(
        Asset,
        models.CASCADE,
        primary_key=True,
    )
    text = models.TextField()
