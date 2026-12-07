from core.models import Session
from django.db.models import Q
from django.utils import timezone

def get_by_token(token: bytes) -> Session | None:
    return (
        Session.objects
        .select_related('user')
        .filter(token=token)
        .filter(user__deleted_at__isnull=True)
        .filter(Q(expires_at__isnull=True) | Q(expires_at__gt=timezone.now()))
        .first()
    )
