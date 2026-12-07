from django.db import models


class AssetOrder(models.TextChoices):
    ASC = 'asc',
    DESC = 'desc',
