from django.db import models


class AuthType(models.TextChoices):
    PASSWORD = "password"
    OAUTH = "oauth"
    PASSKEY = "passkey"
