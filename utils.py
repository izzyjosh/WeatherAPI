
import httpx
from httpx import Response
from httpx import ConnectError
from fastapi import HTTPException, status
from typing import Any
from datetime import datetime
from redis import Redis
import redis.asyncio as redis
import json
from redis.exceptions import ConnectionError as RedisConnectionError

# Local host redis database
redis_db = redis.Redis()

async def fetch_with_cache(url: str, params: dict[str,str], ttl: int = 60):

    # prepare the url 
    request = httpx.Request("GET", url, params=params)
    cache_key = str(request.url)

    try:
        cached = await redis_db.get(cache_key)
    except RedisConnectionError:
        raise HTTPException(status_code=500, detail="Failed to connect to redis")

    if cached:
        return json.loads(cached)

    async with httpx.AsyncClient() as client:
        try:
            response: Response = await client.send(request)
        except ConnectError:
            raise HTTPException(status_code=503, detail="No internet connection - unable to reach upstream service")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="City not found")

    await redis_db.setex(cache_key, ttl, json.dumps(response.json()))

    return response.json()


def success_response(message: str, data: dict[str, Any]) -> dict[str, Any]:

    return {
            "status_code": status.HTTP_200_OK,
            "message": message,
            "data": data
            }

def format_time(timestamp: int, tz_offset: int = 0) -> str:
    return datetime.utcfromtimestamp(timestamp + tz_offset).strftime("%H: %M: %S")
