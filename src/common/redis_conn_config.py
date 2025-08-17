import os

class RedisConfig:
    """Redis连接配置类"""
    
    def __init__(self):
        # 在初始化时从环境变量获取值，如果环境变量不存在则使用默认值
        self._host = os.getenv("REDIS_HOST", "localhost")
        self._port = int(os.getenv("REDIS_PORT", 6379))
        self._username = os.getenv("REDIS_USERNAME", None)
        self._password = os.getenv("REDIS_PASSWORD", None)
        self._db = int(os.getenv("REDIS_DB", 0))
    
    @property
    def host(self):
        """获取Redis主机地址"""
        return self._host
    
    @host.setter
    def host(self, value):
        """设置Redis主机地址"""
        self._host = value
    
    @property
    def port(self):
        """获取Redis端口"""
        return self._port
    
    @port.setter
    def port(self, value):
        """设置Redis端口"""
        self._port = value
    
    @property
    def username(self):
        """获取Redis用户名"""
        return self._username
    
    @username.setter
    def username(self, value):
        """设置Redis用户名"""
        self._username = value
    
    @property
    def password(self):
        """获取Redis密码"""
        return self._password
    
    @password.setter
    def password(self, value):
        """设置Redis密码"""
        self._password = value
    
    @property
    def db(self):
        """获取Redis数据库编号"""
        return self._db
    
    @db.setter
    def db(self, value):
        """设置Redis数据库编号"""
        self._db = value

# 全局Redis配置实例
redis_config = RedisConfig()