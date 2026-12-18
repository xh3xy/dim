from core.api.authentication import authentication_router
from core.enums import ImmichCookie
from core.enums import AuthType
from core.repositories.user import get_by_email
from core.schemas.auth import LoginResponseSchema
from core.schemas.auth import LoginCredentialSchema
from core.services.auth import create_login_response
from core.utils.request import get_login_details
from django.contrib.auth.hashers import check_password
from django.contrib.auth.hashers import make_password
from django.http import HttpRequest
from django.http import HttpResponse
from ninja.errors import HttpError
from loguru import logger


@authentication_router.post("auth/login", response=LoginResponseSchema)
def login(request: HttpRequest, data: LoginCredentialSchema, response: HttpResponse):
    details = get_login_details(request)

    # TODO: Later
    # const config = await this.getConfig({ withCache: false });
    # if (!config.passwordLogin.enabled) {
    #   throw new UnauthorizedException('Password login has been disabled');
    # }

    user = get_by_email(data.email)
    is_authenticated = (
        check_password(data.password, user.password)
        if user
        else check_password(data.password, make_password(None))
    )

    if not user or not user.password or not is_authenticated:
        logger.warning(
            f"Failed login attempt for user {data.email} from ip address {details.client_ip}"
        )
        raise HttpError(401, "Incorrect email or password")

    body = create_login_response(user, details)

    response.set_cookie(
        ImmichCookie.ACCESS_TOKEN, body.accessToken, secure=details.is_secure
    )
    response.set_cookie(
        ImmichCookie.AUTH_TYPE, AuthType.PASSWORD, secure=details.is_secure
    )
    response.set_cookie(ImmichCookie.IS_AUTHENTICATED, "true", secure=details.is_secure)

    return body
