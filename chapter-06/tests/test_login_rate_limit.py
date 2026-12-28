import pytest

pytestmark = pytest.mark.asyncio

async def login(client, username="alice", password="wrong"):
    return await client.post("/login", json={"username": username, "password": password})

async def test_malformed_request_returns_422_not_500(client):
    resp = await client.post("/login", json={"username": "alice"})
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)

async def test_sixth_failed_attempt_is_blocked(client):
    for _ in range(5):
        assert (await login(client)).status_code == 401
    blocked = await login(client)
    assert blocked.status_code == 429
    assert "Retry-After" in blocked.headers
    assert int(blocked.headers["Retry-After"]) >= 0

async def test_successful_login_does_not_count_against_limit(client):
    for _ in range(10):
        response = await login(client, "bob", "correct-password")
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "user": {"username": "bob"}}

async def test_success_resets_the_counter(client):
    for _ in range(4):
        assert (await login(client)).status_code == 401
    assert (await login(client, password="correct-password")).status_code == 200
    for _ in range(5):
        assert (await login(client)).status_code == 401
    assert (await login(client)).status_code == 429

async def test_two_usernames_same_ip_have_independent_counters(client):
    for _ in range(5):
        assert (await login(client)).status_code == 401
    assert (await login(client)).status_code == 429
    assert (await login(client, "bob")).status_code == 401
