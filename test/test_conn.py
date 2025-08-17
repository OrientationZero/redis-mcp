from src.common.connection import redis_manager
import asyncio

async def test():
    await redis_manager.connect()
    print(await redis_manager.get_string("name"))
    await redis_manager.disconnect()

if __name__ == '__main__':
    asyncio.run(test())