"""
ASGI config for devtasker project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

"""
Arr, the ASGI helm—Channels be takin' the wheel now!
Why? Daphne serves both HTTP and WebSocket like a captain commandin' two decks.
"""
import os
from django.core.asgi import get_default_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from tasks import routing  # We'll create this next, like chartin' the WebSocket routes

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'devtasker.settings')

application = ProtocolTypeRouter({
    "http": get_default_application(),  # Regular Django views, arr!
    "websocket": AuthMiddlewareStack(   # WebSockets with auth—like only logged-in swabs allowed
        URLRouter(
            routing.websocket_urlpatterns  # Our WebSocket map—coming right up!
        )
    ),
})