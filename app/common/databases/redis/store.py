from app.common.databases.redis.client import RedisClient
from app.common.exceptions.database.redis import ExhaustionException

from app.common.utils.locks.alruCache import alruCache


import logging

_client = None
logger = logging.getLogger("common")

async def initClient():
    global _client
    if _client is None:
        _client = RedisClient()
        await _client.initRedisClient()


@alruCache
async def getRedisClient():
    try:
        if _client is None:
            await initClient()
        return _client
    except Exception as e:
        logger.error(f"Could not get redis client : {e}")
        raise ExhaustionException()