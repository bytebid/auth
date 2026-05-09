from app.common.config.client import Config

from os import getenv

from functools import lru_cache


_config = None

def initClient():
    global _config
    if _config is not None:
        return
    _config = Config(
        redisUrl=getenv("REDIS_URL"),
        developer=getenv("DEVELOPER")
    )

@lru_cache(maxsize=1)
def getConfig():
    if not _config:
        initClient()
    return _config