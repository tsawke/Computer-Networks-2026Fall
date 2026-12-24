import asyncio
import websockets


class DanmakuServer:
    def __init__(self):
        self.clients = set()

    async def reply(self, websocket):
        self.clients.add(websocket)
        try:
            async for message in websocket:
                await asyncio.gather(*(client.send(message) for client in tuple(self.clients)))
        finally:
            self.clients.remove(websocket)


async def main():
    server = DanmakuServer()
    async with websockets.serve(server.reply, '127.0.0.1', 8765):
        print("WebSocket server: ws://127.0.0.1:8765", flush=True)
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
