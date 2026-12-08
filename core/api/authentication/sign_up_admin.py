from core.api.authentication import authentication_router
from django.http import HttpRequest
from core.services.auth import authenticate_setup
from core.schemas.authentication.sign_up_admin import SignUpAdminIn
from core.dtos.user import UserAdminResponseSchema
from core.models import User
from core.dtos.user import map_admin_user
from core.services.user import create_user

@authentication_router.post('auth/admin-sign-up', response=UserAdminResponseSchema, auth=authenticate_setup)
def sign_up_admin(request: HttpRequest, data: SignUpAdminIn):
    admin_user = create_user(
        User(
            email=data.email,
            name=data.name,
            password=data.password,
            is_admin=True,
            storage_label='admin',
        )
    )

    return map_admin_user(admin_user)
