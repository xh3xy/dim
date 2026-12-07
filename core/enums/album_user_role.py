from django.db import models


class AlbumUserRole(models.TextChoices):
    EDITOR = 'editor',
    OWNER = 'owner',
    VIEWER = 'viewer',
