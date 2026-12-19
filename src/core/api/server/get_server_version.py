from django.http import HttpRequest

from core.api.server import server_router
from core.constants import SERVER_VERSION
from core.schemas.server import ServerVersionResponseSchema


@server_router.get(
    "server/version", response=ServerVersionResponseSchema, by_alias=True
)
def get_server_version(request: HttpRequest):
    return ServerVersionResponseSchema.from_semver(SERVER_VERSION)
