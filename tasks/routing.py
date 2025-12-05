"""WebSocket routing for the `tasks` app.

Defines channel routes used by ASGI consumers. Each project has a
dedicated channel path for real-time updates.
"""
from django.urls import path
from . import consumers

websocket_urlpatterns = [
    path('ws/project/<int:project_id>/', consumers.ProjectConsumer.as_asgi()),
]