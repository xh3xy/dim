from core.models.asset_face import AssetFace
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from core.models.person_group import PersonGroup
from dim.config import config
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.indexes import OpClass
from django.db import models

class CurrentDate(models.Func):
    template = 'CURRENT_DATE'
    output_field = models.DateField()

class Person(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('owner_id', 'person_group_id')
    owner = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='ownerId',
    )
    person_group = models.ForeignKey(
        PersonGroup,
        models.CASCADE,
        db_column='personGroupId',
    )
    # created_at - Inherited
    # updated_at - Inherited
    name = models.CharField(default='')
    thumbnail_path = models.CharField(default='', db_column='thumbnailPath')
    is_hidden = models.BooleanField(default=False, db_column='isHidden')
    birth_date = models.DateField(null=True, db_column='birthDate')
    face_asset = models.ForeignKey(
        AssetFace,
        models.SET_NULL,
        null=True,
        db_column='faceAssetId',
    )
    is_favorite = models.BooleanField(default=False, db_column='isFavorite')
    color = models.CharField(null=True)
    # update_id - Inherited

    class Meta:
        managed = config.db_managed
        db_table = 'person'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(birth_date__lte=CurrentDate()) | models.Q(birth_date__isnull=True),
                name='person_birthDate_chk',
            ),
        ]
