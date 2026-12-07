from django.db import models


class UserStatus(models.TextChoices):
    ACTIVE = 'active',
    REMOVING = 'removing',
    DELETED = 'deleted',
