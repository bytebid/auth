from redis.asyncio import Redis, from_url
from app.common.exceptions.database.redis import InvalidSetter
from app.common.config import getConfig

class RedisClient:
    def __init__(self):
        self._client = None
    
    @property
    def client(self) -> Redis:
        return self._client

    @client.setter
    def setClient(self, value):
        if not isinstance(value, Redis):
            raise InvalidSetter

    async def initRedisClient(self):
        _config = getConfig()
        self.client = from_url(
            url=_config.redisUrl
        )