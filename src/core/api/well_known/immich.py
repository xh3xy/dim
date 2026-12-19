from django.http import HttpRequest

from core.api.well_known import well_known_router
from core.schemas.server import WellKnownImmichApiPath, WellKnownImmichResponse


@well_known_router.get(
    "immich",
    response=WellKnownImmichResponse,
    include_in_schema=False,
)
def immich(request: HttpRequest):
    return WellKnownImmichResponse(api=WellKnownImmichApiPath(endpoint="/api"))
