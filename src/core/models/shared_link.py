from django.db import models

from src.core.models.album import Album
from src.core.models.mixins import CreatedAtMixin, UuidPrimaryMixin
from src.core.models.user import User


class SharedLink(UuidPrimaryMixin, CreatedAtMixin):
    description = models.CharField(null=True)
    user = models.ForeignKey(User, models.CASCADE)
    key = models.BinaryField(unique=True)
    type = models.CharField()
    # created_at - Inherited
    expires_at = models.DateTimeField(null=True)
    allow_upload = models.BooleanField(default=False)
    album = models.ForeignKey(Album, models.CASCADE, null=True)
    allow_download = models.BooleanField(default=True)
    show_exif = models.BooleanField(default=True)
    password = models.CharField(null=True)
    slug = models.CharField(null=True, unique=True)
