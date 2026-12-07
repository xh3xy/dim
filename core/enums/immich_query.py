from django.db import models


class ImmichQuery(models.TextChoices):
    SHARED_LINK_KEY = 'key',
    SHARED_LINK_SLUG = 'slug',
    API_KEY = 'apiKey',
    SESSION_KEY = 'sessionKey',
