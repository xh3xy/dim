from core.models.asset import Asset
from dim.config import config
from django.db import models


class SmartSearch(models.Model):
    asset = models.OneToOneField(
        Asset,
        models.CASCADE,
        db_column='assetId',
        primary_key=True,
    )
    embedding = models.TextField()

    class Meta:
        managed = config.db_managed
        db_table = 'smart_search'
