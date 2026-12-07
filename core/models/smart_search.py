from core.models.asset import Asset
from django.db import models


class SmartSearch(models.Model):
    asset = models.OneToOneField(
        Asset,
        models.CASCADE,
        primary_key=True,
    )
    embedding = models.TextField()
