import pytest
from app.config import settings

pytestmark = pytest.mark.asyncio

async def reset(client, username="alice"):
    return await client.post("/password-reset", json={"username": username})

async def test_sixth_reset_is_blocked(client):
    for _ in range(5):
        assert (await reset(client)).status_code == 200
    result = await reset(client)
    assert result.status_code == 429
    assert "Retry-After" in result.headers

async def test_reset_configuration(client, monkeypatch):
    monkeypatch.setattr(settings, "PASSWORD_RESET_RATE_LIMIT_MAX_ATTEMPTS", 2)
    monkeypatch.setattr(settings, "PASSWORD_RESET_RATE_LIMIT_WINDOW_SECONDS", 30)
    for _ in range(2):
        assert (await reset(client)).status_code == 200
    blocked = await reset(client)
    assert blocked.status_code == 429
    assert 0 <= int(blocked.headers["Retry-After"]) <= 30

async def test_failed_logins_do_not_block_reset(client):
    for _ in range(5):
        assert (await client.post("/login", json={"username": "alice", "password": "wrong"})).status_code == 401
    assert (await reset(client)).status_code == 200

async def test_reset_does_not_block_login(client):
    for _ in range(5):
        assert (await reset(client)).status_code == 200
    assert (await client.post("/login", json={"username": "alice", "password": "wrong"})).status_code == 401

async def test_reset_usernames_are_independent(client):
    for _ in range(5):
        assert (await reset(client)).status_code == 200
    assert (await reset(client, "bob")).status_code == 200
