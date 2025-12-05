import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Task, Comment  # We'll add Comment model in a sec

class ProjectConsumer(AsyncWebsocketConsumer):
    """ASGI consumer for project-based WebSocket collaboration.

    This consumer manages a group channel per project and handles two
    primary message types from the frontend: `task_update` and `comment`.
    Database operations are executed via `sync_to_async` because Django's
    ORM is synchronous.
    """
    async def connect(self):
        self.project_id = self.scope['url_route']['kwargs']['project_id']
        self.room_group_name = f'project_{self.project_id}'
        # Join the channel group for this project so this connection will
        # receive broadcast messages for project updates.
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Remove this connection from the project group on disconnect.
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket (frontend)
    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data['type']

        if message_type == 'task_update':
            task_id = data['task_id']
            is_completed = data['is_completed']
            # Update the task record in the database.
            await sync_to_async(Task.objects.filter(pk=task_id).update)(is_completed=is_completed)

            # Broadcast the update to all group members.
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'task_update',
                    'task_id': task_id,
                    'is_completed': is_completed
                }
            )
        elif message_type == 'comment':
            comment_text = data['text']
            task_id = data['task_id']
            user = self.scope["user"]

            # Persist the comment and broadcast it to the group.
            comment = await sync_to_async(Comment.objects.create)(
                task_id=task_id,
                author=user,
                text=comment_text
            )

            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'new_comment',
                    'comment': {
                        'id': comment.id,
                        'text': comment.text,
                        'author': user.username,
                        'task_id': task_id
                    }
                }
            )

    # Handlers for messages sent to the group
    async def task_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'task_update',
            'task_id': event['task_id'],
            'is_completed': event['is_completed']
        }))

    async def new_comment(self, event):
        await self.send(text_data=json.dumps({
            'type': 'new_comment',
            'comment': event['comment']
        }))