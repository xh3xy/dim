from core.models import User
from core.models import ClusterGroup
from ninja.errors import HttpError
from loguru import logger
from django.contrib.auth.hashers import make_password
from sanitize_filename import sanitize
from django.db import transaction
from core.repositories.user import get_by_email
from core.repositories.user import has_admin

def create_user(dto: User) -> User:
    exists = get_by_email(dto.email)
    if exists:
        logger.debug('User creation rejected: user already exists')
        raise HttpError(400, 'Email is not available')

    if not dto.is_admin:
        local_admin = has_admin()
        if not local_admin :
            raise HttpError(400, 'The first registered account must be the administrator.')

    if dto.password:
        dto.password = make_password(dto.password)
    if dto.storage_label:
        dto.storage_label = sanitize(dto.storage_label)

    with transaction.atomic():
        cluster_group = ClusterGroup.objects.create()
        dto.cluster_group = cluster_group
        dto.save()

    # TODO: Emit event

    return dto
