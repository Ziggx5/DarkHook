import asyncio
import threading
from python_modules.database_manipulation import connect_db, add_event

class FakeHttp:
    def __init__(self, notifier):
        self.loop = None
        self.stop_event = None
        self.thread = None
        self.ready = threading.Event()
        self.database = None
        self.notifier = notifier

    async def handle_client(self, reader, writer):
        try:
            ip = writer.get_extra_info('peername')[0]

            try:
                data = await asyncio.wait_for(reader.read(1024), timeout=3)
            except asyncio.TimeoutError:
                data = b""

            add_event(self.database, ip, "HTTP", "8080", data)
            self.notifier.new_event_signal.emit()
        finally:
            writer.close()
            await writer.wait_closed()

    async def fake_http(self):
        self.loop = asyncio.get_event_loop()
        self.stop_event = asyncio.Event()
        self.database = connect_db()

        try:
            server = await asyncio.start_server(self.handle_client, "127.0.0.1", 8080)
        except OSError as e:
            print(e)
            self.ready.set()
            self.database.close()
            return

        self.ready.set()
        print("server listening")

        async with server:
            await self.stop_event.wait()

        print("server stopped")
        self.database.close()

    def start_fake_http(self):
        if self.thread is not None and self.thread.is_alive():
            return

        self.ready.clear()

        self.thread = threading.Thread(target=lambda: asyncio.run(self.fake_http()), daemon=True)
        self.thread.start()

        self.ready.wait(timeout=3)

    def stop_fake_http(self):
        if self.thread is None or not self.thread.is_alive():
            return

        self.loop.call_soon_threadsafe(self.stop_event.set)
        self.thread.join(timeout=3)