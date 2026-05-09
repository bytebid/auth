import asyncio
from functools import wraps

_cache = {}
_locks = {}

def alruCache(func):
    @wraps(func)
    async def executeInternalWrapper(*args, **kwargs):

        if (key := func) in _locks:
            _lock = _locks[key]
        else:
            _lock = asyncio.Lock()
            _locks[key] = _lock

        async with _lock:
            if (key) in _cache:
                return _cache.get(key)
            _result = func(*args, **kwargs)
            if asyncio.iscoroutine(_result):    _result = await _result
            _cache[key] = _result

            return _result
    return executeInternalWrapper