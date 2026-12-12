import os
from redis.asyncio import Redis
from redis.exceptions import RedisError


configRedis = Redis(
    host=os.getenv("REDIS_URL"),
    port=os.getenv("REDIS_PORT"),
    decode_responses=True,
    socket_connect_timeout=1,
    socket_timeout=1,
    retry_on_timeout=False
)


async def RedisConnection():
    try:
        await configRedis.ping()
        print("Redis connected successfully!")
        return True

    except RedisError as error:
        print("Redis error:", error)
        return False