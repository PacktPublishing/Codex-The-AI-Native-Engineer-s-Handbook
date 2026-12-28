# Chapter 2 — Specifications and Context
From this directory, create/activate a Python 3.11+ virtual environment, then run:
```sh
pip install -r requirements.txt
docker run --rm -d --name handbook-redis -p 127.0.0.1:6379:6379 redis:7
python -m pytest -q
uvicorn app.main:app --reload
```
Use only a disposable Redis instance. Set TEST_REDIS_URL if using a different test Redis. Stop the container afterwards with docker stop handbook-redis.

The runnable implementation follows the book's fixed-window teaching algorithm. The test fixture and two additional test cases complete the printed listings; FastAPI's validation response uses detail. The authentication stub is deliberately not real authentication. The check and increment are separate operations, so concurrent requests can exceed the sequential threshold; production implementations need atomic enforcement and appropriate identity/proxy handling. The tests cover the specified sequential scenarios, not production readiness. The illustrative in-memory example intentionally fails the design requirements.
