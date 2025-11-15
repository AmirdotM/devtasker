"""
Arr, the WebSocket routin'—like signal flags tellin' consumers where to listen!
"""
from django.urls import path
from . import consumers  # Our consumer crew—comin' next

websocket_urlpatterns = [
    path('ws/project/<int:project_id>/', consumers.ProjectConsumer.as_asgi()),  # One channel per project—like a private tavern
]