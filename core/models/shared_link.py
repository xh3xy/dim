from core.models.album import Album
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models


class SharedLink(UuidPrimaryMixin, CreatedAtMixin):
    description = models.CharField(null=True)
    user = models.ForeignKey(User, models.CASCADE, db_column='userId')
    key = models.BinaryField(unique=True)
    type = models.CharField()
    # created_at - Inherited
    expires_at = models.DateTimeField(null=True, db_column='expiresAt')
    allow_upload = models.BooleanField(default=False, db_column='allowUpload')
    album = models.ForeignKey(
        Album,
        models.CASCADE,
        null=True,
        db_column='albumId',
    )
    allow_download = models.BooleanField(default=True, db_column='allowDownload')
    show_exif = models.BooleanField(default=True, db_column='showExif')
    password = models.CharField(null=True)
    slug = models.CharField(null=True, unique=True)

    class Meta:
        managed = config.db_managed
        db_table = 'shared_link'
