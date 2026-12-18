from django.db import models


class SystemMetadataKey(models.TextChoices):
    MEDIA_LOCATION = 'MediaLocation'
    REVERSE_GEOCODING_STATE = 'reverse-geocoding-state'
    FACIAL_RECOGNITION_STATE = 'facial-recognition-state'
    MEMORIES_STATE = 'memories-state'
    ADMIN_ONBOARDING = 'admin-onboarding'
    MAINTENANCE_MODE = 'maintenance-mode'
    SYSTEM_CONFIG = 'system-config'
    SYSTEM_FLAGS = 'system-flags'
    VERSION_CHECK_STATE = 'version-check-state'
    LICENSE = 'license'
    INTEGRITY_CHECKSUM_CHECKPOINT = 'integrity-checksum-checkpoint'
