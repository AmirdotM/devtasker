import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Task, Comment  # We'll add Comment model in a sec

class ProjectConsumer(AsyncWebsocketConsumer):
    """
    Arr, the live collaborator—like a parrot relayin' messages across the fleet!
    Why async? Handles many connections smooth as rum, no blockin' the crew.
    """
    async def connect(self):
        self.project_id = self.scope['url_route']['kwargs']['project_id']
        self.room_group_name = f'project_{self.project_id}'

        # Join project group—like raisin' yer flag in the tavern
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()  # Accept connection, arr!

    async def disconnect(self, close_code):
        # Leave the tavern when ye sail away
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
            # Update task in DB (sync_to_async 'cause DB be sync)
            await sync_to_async(Task.objects.filter(pk=task_id).update)(is_completed=is_completed)

            # Broadcast to group—like shoutin' across the deck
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

            # Save comment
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

    # Receive from group—like hearin' the shout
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