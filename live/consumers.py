import json
from channels.generic.websocket import AsyncWebsocketConsumer

class LiveConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = "live_trolleys"
        await self.accept()

        # ✅ confirm WS actually sends
        await self.send(text_data=json.dumps({"type":"status","msg":"ws connected"}))

        # ✅ then group add
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.send(text_data=json.dumps({"type":"status","msg":"group added"}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("live_trolleys", self.channel_name)

    async def trolley_update(self, event):
        await self.send(text_data=json.dumps(event["data"]))