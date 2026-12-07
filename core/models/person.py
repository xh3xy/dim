from core.models.asset_face import AssetFace
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UpdateIdMixin
from core.models.user import User
from core.models.person_group import PersonGroup
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.indexes import OpClass
from django.db import models

#TODO: Check later
# class CurrentDate(models.Func):
#     template = 'CURRENT_DATE'
#     output_field = models.DateField()

class Person(CreatedAtMixin, UpdatedAtMixin, UpdateIdMixin):
    pk = models.CompositePrimaryKey('owner_id', 'person_group_id')
    owner = models.ForeignKey(
        User,
        models.CASCADE,
    )
    person_group = models.ForeignKey(
        PersonGroup,
        models.CASCADE,
    )
    # created_at - Inherited
    # updated_at - Inherited
    name = models.CharField(default='')
    thumbnail_path = models.CharField(default='')
    is_hidden = models.BooleanField(default=False)
    birth_date = models.DateField(null=True)
    face_asset = models.ForeignKey(
        AssetFace,
        models.SET_NULL,
        null=True
    )
    is_favorite = models.BooleanField(default=False)
    color = models.CharField(null=True)
    # update_id - Inherited

    # class Meta:
    #     constraints = [
    #         models.CheckConstraint(
    #             condition=models.Q(birth_date__lte=CurrentDate()) | models.Q(birth_date__isnull=True),
    #             name='person_birthDate_chk',
    #         ),
    #     ]
