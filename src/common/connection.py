import os
from typing import Optional
import redis.asyncio as redis
from src.common.redis_conn_config import redis_config, RedisConfig


class RedisManager:
    """Redis 连接管理器"""

    def __init__(self, config: RedisConfig = None):
        self.redis_client: Optional[redis.Redis] = None
        # 如果传入了配置实例，则使用该实例，否则使用全局配置实例
        self.config = config or redis_config

    async def connect(self):
        """连接到 Redis"""
        # 直接使用配置实例中的值
        redis_host = self.config.host
        redis_port = self.config.port
        redis_username = self.config.username
        redis_password = self.config.password
        redis_db = self.config.db

        # 创建连接参数字典
        connection_params = {
            "host": redis_host,
            "port": redis_port,
            "db": redis_db,
            "decode_responses": True
        }

        # 只有当用户名或密码存在时才添加它们
        if redis_username:
            connection_params["username"] = redis_username
        if redis_password:
            connection_params["password"] = redis_password

        self.redis_client = redis.Redis(**connection_params)

        # 测试连接
        await self.redis_client.ping()
        print(f"Connected to Redis at {redis_host}:{redis_port}")

    async def disconnect(self):
        """断开 Redis 连接"""
        if self.redis_client:
            await self.redis_client.aclose()
            print("Disconnected from Redis")

    async def get_string(self, key: str) -> Optional[str]:
        """获取 Redis 中的字符串值"""
        if not self.redis_client:
            raise RuntimeError("Redis client not connected")

        value = await self.redis_client.get(key)
        return value


# 创建 Redis 管理器实例
redis_manager = RedisManager()