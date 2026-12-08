from django.db.models import TextChoices


class UserMetadataKey(TextChoices):
    PREFERENCES = 'preferences',
    LICENSE = 'license',
    ONBOARDING = 'onboarding',
