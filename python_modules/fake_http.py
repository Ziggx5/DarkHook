import asyncio

async def handle_client(reader, writer):
    ip = writer.get_extra_info('peername')[0]
    print(ip)
    writer.close()
    await writer.wait_closed()

async def fake_http():
    server = await asyncio.start_server(handle_client, '127.0.0.1', 8000)
    print("Server listening")

    async with server:
        await server.serve_forever()

def run_server():
    asyncio.run(fake_http())