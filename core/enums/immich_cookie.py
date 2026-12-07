from django.db import models


class ImmichCookie(models.TextChoices):
    ACCESS_TOKEN = 'immich_access_token',
    MAINTENANCE_TOKEN = 'immich_maintenance_token',
    AUTH_TYPE = 'immich_auth_type',
    IS_AUTHENTICATED = 'immich_is_authenticated',
    SHARED_LINK_TOKEN = 'immich_shared_link_token',
    OAUTH_STATE = 'immich_oauth_state',
    OAUTH_CODE_VERIFIER = 'immich_oauth_code_verifier',
