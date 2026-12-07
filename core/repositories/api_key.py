from core.models import ApiKey

def get_key(hashed_token: bytes) -> ApiKey | None:
    return (
        ApiKey.objects
        .select_related('user')
        .filter(key=hashed_token)
        .filter(user__deleted_at__isnull=True)
        .first()
    )
