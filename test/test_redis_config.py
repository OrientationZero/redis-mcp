from src.common.connection import redis_manager
from src.common.redis_conn_config import redis_config
import asyncio
import os

async def test():
    # 可以通过环境变量设置Redis配置
    # os.environ["REDIS_HOST"] = "localhost"
    # os.environ["REDIS_PORT"] = "6379"
    # os.environ["REDIS_USERNAME"] = "myuser"
    # os.environ["REDIS_PASSWORD"] = "mypassword"
    # os.environ["REDIS_DB"] = "1"
    
    # 也可以通过代码直接设置配置
    # redis_config.host = "localhost"
    # redis_config.port = 6379
    # redis_config.username = "myuser"
    # redis_config.password = "mypassword"
    # redis_config.db = 1
    
    print(f"Redis config: host={redis_config.host}, port={redis_config.port}, "
          f"username={redis_config.username}, db={redis_config.db}")
    
    try:
        await redis_manager.connect()
        print("Redis connection successful!")
        
        # 测试设置和获取值
        await redis_manager.redis_client.set("test_key", "test_value")
        value = await redis_manager.redis_client.get("test_key")
        print(f"Retrieved value: {value}")
        
    except Exception as e:
        print(f"Redis connection failed: {e}")
    finally:
        await redis_manager.disconnect()

if __name__ == '__main__':
    asyncio.run(test())