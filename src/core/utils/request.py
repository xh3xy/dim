import re

from django.http import HttpRequest
from django.http.request import HttpHeaders
from ipware import get_client_ip
from ua_parser import parse

from src.core.schemas.auth import LoginDetails


def get_app_version_from_ua(ua: str) -> str | None:
    match = (
        re.match(r"^immich-(?:android|ios|unknown)/(?P<appVersion>.+)$", ua)
        # legacy format
        or re.match(r"^Immich_(?:Android|iOS|Unknown)_(?P<appVersion>.+)$", ua)
    )

    return match.group("appVersion") if match else None


def get_user_agent_details(headers: HttpHeaders) -> tuple[str, str, str | None]:
    user_agent = headers.get("user-agent", "")

    result = parse(user_agent)
    browser = result.user_agent.family if result.user_agent else None
    os = result.os.family if result.os else None
    app_version = get_app_version_from_ua(user_agent)

    return (
        browser or headers.get("devicemodel") or "",
        os or headers.get("devicetype") or "",
        app_version,
    )


def get_login_details(request: HttpRequest) -> LoginDetails:
    client_ip, _ = get_client_ip(request)
    secure = request.is_secure()

    dev_model, dev_type, app_version = get_user_agent_details(request.headers)

    return LoginDetails(
        client_ip=client_ip if client_ip else "Unknown",
        is_secure=secure,
        device_type=dev_type,
        device_os=dev_model,
        app_version=app_version,
    )
