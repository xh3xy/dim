from core.models.asset_face import AssetFace
from dim.config import config
from django.db import models


class FaceSearch(models.Model):
    face = models.OneToOneField(
        AssetFace,
        models.CASCADE,
        db_column='faceId',
        primary_key=True,
    )
    embedding = models.TextField()

    class Meta:
        managed = config.db_managed
        db_table = 'face_search'
