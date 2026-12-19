from django.db import models

from core.models.asset_face import AssetFace


class FaceSearch(models.Model):
    face = models.OneToOneField(
        AssetFace,
        models.CASCADE,
        primary_key=True,
    )
    embedding = models.TextField()
