from django.db import models

from src.core.models.asset_face import AssetFace


class FaceSearch(models.Model):
    face = models.OneToOneField(
        AssetFace,
        models.CASCADE,
        primary_key=True,
    )
    embedding = models.TextField()
