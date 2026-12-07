from django.db import models


class VideoCodec(models.TextChoices):
    H264 = 'h264',
    HEVC = 'hevc',
    VP9 = 'vp9',
    AV1 = 'av1',
