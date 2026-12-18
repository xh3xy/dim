from django.http import HttpRequest

from src.core.api.server import server_router
from src.core.constants import SERVER_VERSION
from src.core.enums.permission import Permission
from src.core.schemas.server import ServerApkLinksSchema
from src.core.services.auth import authenticate


@server_router.get(
    "server/apk-links",
    response=ServerApkLinksSchema,
    auth=authenticate(permission=Permission.SERVER_APK_LINKS),
)
def get_apk_links(request: HttpRequest):
    BASE_URL = (
        f"https://github.com/immich-app/immich/releases/download/v{SERVER_VERSION}"
    )

    return {
        "arm64v8a": f"{BASE_URL}/app-arm64-v8a-release.apk",
        "armeabiv7a": f"{BASE_URL}/app-armeabi-v7a-release.apk",
        "universal": f"{BASE_URL}/app-release.apk",
        "x86_64": f"{BASE_URL}/app-x86_64-release.apk",
    }
