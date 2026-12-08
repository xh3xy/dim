from core.models import User
from uuid import UUID

def get(user_id: UUID, with_deleted: bool = False):
    users = User.objects.prefetch_related('metadata').filter(id=user_id)

    if not with_deleted:
        users = users.filter(deleted_at__isnull=True)

    return users.first()

def get_by_email(email: str) -> User | None:
    return (
        User.objects
            .filter(email=email, deleted_at__isnull=True)
            .prefetch_related('metadata')
    ).first()

def has_admin():
    return (
        User.objects
        .filter(is_admin=True, deleted_at__isnull=True)
        .exists()
    )