from django.http.request import HttpHeaders
from ua_parser import parse
import re

def get_app_version_from_ua(ua: str) -> str | None:
    match = (
        re.match(r'^immich-(?:android|ios|unknown)/(?P<appVersion>.+)$', ua)

        # legacy format
        or re.match(r'^Immich_(?:Android|iOS|Unknown)_(?P<appVersion>.+)$', ua)
    )

    return match.group('appVersion') if match else None

def get_user_agent_details(headers: HttpHeaders) -> tuple[str, str, str | None]:
    user_agent = headers.get('user-agent', '')

    result = parse(user_agent)
    browser = result.user_agent.family if result.user_agent else None
    os = result.os.family if result.os else None
    app_version = get_app_version_from_ua(user_agent)

    return (
        browser or headers.get('devicemodel') or '',
        os or headers.get('devicetype') or '',
        app_version,
    )
