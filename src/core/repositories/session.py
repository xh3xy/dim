from uuid import UUID

from django.db.models import Q
from django.utils import timezone

from src.core.models import Session


def get(id: UUID) -> Session | None:
    return Session.objects.filter(id=id).first()


def get_by_token(token: bytes) -> Session | None:
    return (
        Session.objects.select_related("user")
        .filter(token=token)
        .filter(user__deleted_at__isnull=True)
        .filter(Q(expires_at__isnull=True) | Q(expires_at__gt=timezone.now()))
        .first()
    )
