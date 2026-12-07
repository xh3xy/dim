from django.db import models


class ImmichHeader(models.TextChoices):
    API_KEY = 'x-api-key',
    USER_TOKEN = 'x-immich-user-token',
    SESSION_TOKEN = 'x-immich-session-token',
    SHARED_LINK_KEY = 'x-immich-share-key',
    SHARED_LINK_SLUG = 'x-immich-share-slug',
    CHECKSUM = 'x-immich-checksum',
    CORRELATION_ID = 'X-Correlation-ID',
    HLS_INIT_SEGMENT = 'x-immich-hls-msn',
    HLS_POSITION = 'x-immich-hls-pos',
