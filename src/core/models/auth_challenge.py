from django.db import models

from src.core.models.mixins import CreatedAtMixin, UuidPrimaryMixin
from src.core.models.user import User


class AuthChallenge(UuidPrimaryMixin, CreatedAtMixin):
    type = models.CharField()
    challenge = models.CharField(unique=True)
    user = models.ForeignKey(
        User,
        models.CASCADE,
        null=True,
    )
    # created_at - Inherited
    expires_at = models.DateTimeField()
