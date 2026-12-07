from core.models.mixins import CreatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from core.models.user import User
from dim.config import config
from django.db import models


class AuthChallenge(UuidPrimaryMixin, CreatedAtMixin):
    type = models.CharField()
    challenge = models.CharField(unique=True)
    user = models.ForeignKey(
        User,
        models.CASCADE,
        db_column='userId',
        null=True,
    )
    # created_at - Inherited
    expires_at = models.DateTimeField(db_column='expiresAt')

    class Meta:
        managed = config.db_managed
        db_table = 'auth_challenge'
