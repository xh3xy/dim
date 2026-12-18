from django.http import HttpRequest

from src.core.api.authentication import authentication_router
from src.core.models import User
from src.core.schemas.auth import SignUpSchema
from src.core.schemas.user import map_admin_user, UserAdminResponseSchema
from src.core.services.auth import authenticate_setup
from src.core.services.user import create_user


@authentication_router.post(
    "auth/admin-sign-up", response=UserAdminResponseSchema, auth=authenticate_setup
)
def sign_up_admin(request: HttpRequest, data: SignUpSchema):
    admin_user = create_user(
        User(
            email=data.email,
            name=data.name,
            password=data.password,
            is_admin=True,
            storage_label="admin",
        )
    )

    return map_admin_user(admin_user)
