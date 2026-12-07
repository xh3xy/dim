from core.models import User
from uuid import UUID

def get(user_id: UUID, with_deleted: bool = False):
    users = User.objects.prefetch_related('metadata').filter(id=user_id)

    if not with_deleted:
        users = users.filter(deleted_at__isnull=True)

    return users.first()