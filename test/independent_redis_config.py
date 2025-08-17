from src.common.redis_conn_config import RedisConfig
from src.common.connection import RedisManager
import asyncio

class CustomRedisService:
    """使用独立Redis配置的服务示例"""
    
    def __init__(self):
        # 创建独立的Redis配置实例
        self.config = RedisConfig()
        # 使用自定义配置创建Redis管理器
        self.redis_manager = RedisManager(self.config)
    
    async def connect_with_custom_config(self):
        """使用自定义配置连接到Redis"""
        # 设置自定义配置
        self.config.host = "192.168.1.100"
        self.config.port = 6380
        self.config.username = "custom_user"
        self.config.password = "custom_password"
        self.config.db = 2
        
        try:
            await self.redis_manager.connect()
            print(f"Connected with custom config: host={self.config.host}, port={self.config.port}, "
                  f"username={self.config.username}, db={self.config.db}")
        except Exception as e:
            print(f"Failed to connect with custom config: {e}")
        finally:
            await self.redis_manager.disconnect()

# 演示使用独立配置实例
async def demo():
    # 使用全局配置
    from src.common.redis_conn_config import redis_config
    redis_config.host = "localhost"
    redis_config.port = 6379
    print(f"Global config: host={redis_config.host}, port={redis_config.port}")
    
    # 创建独立配置实例
    custom_config = RedisConfig()
    custom_config.host = "192.168.1.100"
    custom_config.port = 6380
    print(f"Custom config: host={custom_config.host}, port={custom_config.port}")
    
    # 验证两个配置是独立的
    redis_config.host = "example.com"
    print(f"After modifying global config:")
    print(f"Global config: host={redis_config.host}, port={redis_config.port}")
    print(f"Custom config: host={custom_config.host}, port={custom_config.port}")
    
    # 演示使用独立配置的服务
    print("\n--- Custom Redis Service Demo ---")
    custom_service = CustomRedisService()
    await custom_service.connect_with_custom_config()

if __name__ == '__main__':
    asyncio.run(demo())