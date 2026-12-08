from core.api.server import server_router
from core.schemas.server import ServerPingResponseSchema
from django.http import HttpRequest

@server_router.get('server/ping', response=ServerPingResponseSchema)
def ping_server(request: HttpRequest):
    return {
        'res': 'pong'
    }
