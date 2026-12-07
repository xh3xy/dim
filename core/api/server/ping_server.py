from core.api.server import server_router
from core.schemas.server.ping_server import PingServerOut
from django.http import HttpRequest

@server_router.get('server/ping', response=PingServerOut)
def ping_server(request: HttpRequest):
    return {
        'res': 'pong'
    }
