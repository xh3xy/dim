from importlib import import_module
from pkgutil import walk_packages

from ninja import NinjaAPI
from ninja.errors import HttpError

from .authentication import authentication_router
from .server import server_router
from .well_known import well_known_router


def _import_api_modules():
    for module_info in walk_packages(__path__, prefix=f"{__name__}."):
        if not module_info.ispkg:
            import_module(module_info.name)


api = NinjaAPI(title="DIM APIs")
well_known = NinjaAPI(title="DIM APIs", openapi_url=None)


@api.exception_handler(HttpError)
def on_http_error(request, exc: HttpError):
    return api.create_response(
        request,
        {"message": str(exc)},
        status=exc.status_code,
    )


_import_api_modules()

well_known.add_router("/", well_known_router)

api.add_router("/", authentication_router)
api.add_router("/", server_router)
