from src.settings import Settings
from redis.asyncio import Redis

settings = Settings()


async def init_redis():
    global redis
    redis = Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        db=settings.REDIS_DB,
        password=settings.REDIS_PASSWORD,
        decode_responses=settings.REDIS_DECODE_RESPONSES,
    )

async def close_redis():
    global redis
    if redis:
        await redis.close()

async def get_cache(key: str):
    if not redis:
        raise RuntimeError("Redis não inicializado. A função init_redis() foi invocada?")
    return await redis.get(key)

async def set_cache(key: str, value: str, ttl: int = 300):
    if not redis:
        raise RuntimeError("Redis não inicializado. A função init_redis() foi invocada?")
    await redis.set(key, value, ex=ttl)

async def delete_cache(key: str):
    if not redis:
        raise RuntimeError("Redis não inicializado. A função init_redis() foi invocada?")
    await redis.delete(key)