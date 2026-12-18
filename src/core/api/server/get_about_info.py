from django.http import HttpRequest

from src.core.api.server import server_router
from src.core.constants import SERVER_VERSION
from src.core.enums import SystemMetadataKey
from src.core.enums.permission import Permission
from src.core.repositories.config import get_env
from src.core.repositories.system_metadata_repository import get as get_metadata
from src.core.schemas.server import ServerAboutResponseSchema
from src.core.services.auth import authenticate


@server_router.get(
    "server/about",
    response=ServerAboutResponseSchema,
    auth=authenticate(permission=Permission.SERVER_ABOUT),
    exclude_none=True,
    by_alias=True,
)
def get_apk_links(request: HttpRequest):
    version = f"v{SERVER_VERSION}"
    build_metadata = get_env().build_metadata
    # TODO: build_versions =
    licensed = get_metadata(SystemMetadataKey.LICENSE)

    return ServerAboutResponseSchema(
        version=version,
        version_url=f"https://github.com/xh3xy/dim/releases/tag/{version}",
        licensed=licensed == None,
        **build_metadata.model_dump(),
    )
