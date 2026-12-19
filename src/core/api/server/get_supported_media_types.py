from django.http import HttpRequest

from core.api.server import server_router
from core.schemas.server import ServerMediaTypesResponse
from core.utils.mime_types import IMAGE, SIDECAR, VIDEO


@server_router.get(
    "server/media-types",
    response=ServerMediaTypesResponse,
)
def get_supported_media_types(request: HttpRequest) -> ServerMediaTypesResponse:
    return ServerMediaTypesResponse(
        video=list(VIDEO.keys()),
        image=list(IMAGE.keys()),
        sidecar=list(SIDECAR.keys()),
    )
