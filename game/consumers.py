import json
from channels.generic.websocket import AsyncWebsocketConsumer

# Track players in each room in memory
ROOMS = {}

class AirHockeyConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]
        if not self.user.is_authenticated:
            await self.close()
            return

        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'hockey_{self.room_name}'

        if self.room_name not in ROOMS:
            ROOMS[self.room_name] = {}

        # Assign role: p1 or p2
        room = ROOMS[self.room_name]
        if self.user.username in room:
            self.role = room[self.user.username]
        elif 'p1' not in room.values():
            self.role = 'p1'
            room[self.user.username] = 'p1'
        elif 'p2' not in room.values():
            self.role = 'p2'
            room[self.user.username] = 'p2'
        else:
            await self.close()
            return

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

        # Tell this player their role & notify the room
        await self.send(text_data=json.dumps({
            'type': 'init',
            'role': self.role,
            'username': self.user.username,
            'players': list(room.keys())
        }))

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'room_update',
                'players': list(room.keys()),
                'ready': len(room) == 2
            }
        )

    async def disconnect(self, close_code):
        if hasattr(self, 'room_name') and self.room_name in ROOMS:
            ROOMS[self.room_name].pop(self.user.username, None)
            if not ROOMS[self.room_name]:
                del ROOMS[self.room_name]
            else:
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'room_update',
                        'players': list(ROOMS[self.room_name].keys()),
                        'ready': False
                    }
                )
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        data['sender'] = self.channel_name
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'relay_message',
                'payload': data
            }
        )

    async def relay_message(self, event):
        payload = event['payload']
        # Don't echo paddle/state updates back to the sender to avoid jitter
        if payload.get('sender') != self.channel_name:
            payload.pop('sender', None)
            await self.send(text_data=json.dumps(payload))

    async def room_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'room_update',
            'players': event['players'],
            'ready': event['ready']
        }))
