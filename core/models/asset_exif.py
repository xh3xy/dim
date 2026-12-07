from django.contrib.postgres.fields import ArrayField
from core.models.asset import Asset
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from dim.config import config
from django.db import models

class AssetExif(UpdatedAtMixin, UpdateIdMixin):
    asset = models.OneToOneField(Asset, models.CASCADE, db_column='assetId', primary_key=True)
    make = models.CharField(blank=True, null=True)
    model = models.CharField(blank=True, null=True)
    exif_image_width = models.IntegerField(db_column='exifImageWidth', blank=True, null=True)
    exif_image_height = models.IntegerField(db_column='exifImageHeight', blank=True, null=True)
    file_size_in_byte = models.BigIntegerField(db_column='fileSizeInByte', blank=True, null=True)
    orientation = models.CharField(blank=True, null=True)
    date_time_original = models.DateTimeField(db_column='dateTimeOriginal', blank=True, null=True)
    modify_date = models.DateTimeField(db_column='modifyDate', blank=True, null=True)
    lens_model = models.CharField(db_column='lensModel', blank=True, null=True)
    f_number = models.FloatField(db_column='fNumber', blank=True, null=True)
    focal_length = models.FloatField(db_column='focalLength', blank=True, null=True)
    iso = models.IntegerField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    city = models.CharField(blank=True, null=True)
    state = models.CharField(blank=True, null=True)
    country = models.CharField(blank=True, null=True)
    description = models.TextField(default='')
    fps = models.FloatField(blank=True, null=True)
    exposure_time = models.CharField(db_column='exposureTime', blank=True, null=True)
    live_photo_cid = models.CharField(db_column='livePhotoCID', blank=True, null=True)
    time_zone = models.CharField(db_column='timeZone', blank=True, null=True)
    projection_type = models.CharField(db_column='projectionType', blank=True, null=True)
    profile_description = models.CharField(db_column='profileDescription', blank=True, null=True)
    color_space = models.CharField(db_column='colorspace', blank=True, null=True)
    bits_per_sample = models.IntegerField(db_column='bitsPerSample', blank=True, null=True)
    auto_stack_id = models.CharField(db_column='autoStackId', blank=True, null=True)
    rating = models.IntegerField(blank=True, null=True)
    # updated_at - Inherited
    # update_id - Inherited
    locked_properties = ArrayField(
        models.CharField(blank=True),
        db_column='lockedProperties',
        blank=True,
        null=True,
    )
    tags = ArrayField(models.CharField(), blank=True, null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'asset_exif'
