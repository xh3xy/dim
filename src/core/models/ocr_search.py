from django.db import models

from src.core.models.asset import Asset


class OcrSearch(models.Model):
    asset = models.OneToOneField(
        Asset,
        models.CASCADE,
        primary_key=True,
    )
    text = models.TextField()
