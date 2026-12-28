from redis.asyncio import Redis
from app.config import settings

redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)

def _key(ip: str, username: str, scope: str = "login") -> str:
    return f"{scope}_attempts:{ip}:{username}"

async def is_blocked(ip: str, username: str, *, scope="login", max_attempts=None) -> tuple[bool, int]:
    limit = settings.LOGIN_RATE_LIMIT_MAX_ATTEMPTS if max_attempts is None else max_attempts
    key = _key(ip, username, scope)
    count = await redis.get(key)
    if count is not None and int(count) >= limit:
        return True, max(await redis.ttl(key), 0)
    return False, 0

async def record_failure(ip: str, username: str, *, scope="login", window_seconds=None):
    window = settings.LOGIN_RATE_LIMIT_WINDOW_SECONDS if window_seconds is None else window_seconds
    key = _key(ip, username, scope)
    async with redis.pipeline(transaction=True) as pipe:
        pipe.incr(key)
        pipe.expire(key, window, nx=True)
        await pipe.execute()

async def reset(ip: str, username: str, *, scope="login"):
    await redis.delete(_key(ip, username, scope))
