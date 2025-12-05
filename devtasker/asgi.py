"""
ASGI config for devtasker project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

"""
ASGI config for devtasker project.

It exposes the ASGI callable as a module-level variable named ``application``.

I added some changes for django 4.2 and channels integration revert back to original if issues arise.
"""

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from tasks import routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'devtasker.settings')

django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            routing.websocket_urlpatterns
        )
    ),
})