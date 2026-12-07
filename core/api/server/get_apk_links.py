from core.api.server import server_router
from core.costants import SERVER_VERSION
from core.schemas.server.get_apk_links import GetApkLinksOut
from django.http import HttpRequest
from core.services.auth import authenticate
from core.enums.permission import Permission

@server_router.get('server/apk-links', response=GetApkLinksOut, auth=authenticate(permission=Permission.SERVER_APK_LINKS))
def get_apk_links(request: HttpRequest):
    BASE_URL = f'https://github.com/immich-app/immich/releases/download/v{SERVER_VERSION}'

    return {
        'arm64v8a': f'{BASE_URL}/app-arm64-v8a-release.apk',
        'armeabiv7a': f'{BASE_URL}/app-armeabi-v7a-release.apk',
        'universal': f'{BASE_URL}/app-release.apk',
        'x86_64': f'{BASE_URL}/app-x86_64-release.apk',
    }
