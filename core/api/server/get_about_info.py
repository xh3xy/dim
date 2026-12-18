from core.api.server import server_router
from core.constants import SERVER_VERSION
from core.enums.permission import Permission
from core.schemas.server import ServerAboutResponseSchema
from core.services.auth import authenticate
from core.repositories.config import get_env
from django.http import HttpRequest
from core.constants import SERVER_VERSION
from core.repositories.system_metadata_repository import get as get_metadata
from core.enums import SystemMetadataKey

@server_router.get(
    "server/about",
    response=ServerAboutResponseSchema,
    auth=authenticate(permission=Permission.SERVER_ABOUT),
    exclude_none=True,
    by_alias=True,
)
def get_apk_links(request: HttpRequest):
    version = f'v{SERVER_VERSION}'
    build_metadata = get_env().build_metadata
    # TODO: build_versions =
    licensed = get_metadata(SystemMetadataKey.LICENSE)

    return ServerAboutResponseSchema(
        version=version,
        version_url=f'https://github.com/xh3xy/dim/releases/tag/{version}',
        licensed=licensed == None,
        **build_metadata.model_dump(),
    )
