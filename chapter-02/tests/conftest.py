import os
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from redis.asyncio import Redis
from app import limiter
from app.main import app

@pytest_asyncio.fixture
async def client(monkeypatch):
    # Explicit test URL, disposable Redis only; never flush a shared database.
    url = os.environ.get("TEST_REDIS_URL", "redis://localhost:6379/15")
    connection = Redis.from_url(url, decode_responses=True)
    monkeypatch.setattr(limiter, "redis", connection)
    keys = []
    original_key = limiter._key
    from uuid import uuid4
    prefix = "handbook-test:" + uuid4().hex + ":"
    def isolated_key(*args, **kwargs):
        key = prefix + original_key(*args, **kwargs)
        keys.append(key)
        return key
    monkeypatch.setattr(limiter, "_key", isolated_key)
    try:
        await connection.ping()
        async with AsyncClient(transport=ASGITransport(app=app, client=("127.0.0.1", 12345)), base_url="http://test") as client:
            yield client
    finally:
        if keys:
            await connection.delete(*set(keys))
        await connection.aclose()
