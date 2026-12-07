from django.db import models


class DBVideoCodec(models.TextChoices):
    H264 = 'h264',
    HEVC = 'hevc',
    AV1 = 'av1',
