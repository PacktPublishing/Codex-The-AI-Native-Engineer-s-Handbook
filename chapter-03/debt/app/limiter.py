from redis.asyncio import Redis

redis = Redis.from_url("redis://localhost:6379/0", decode_responses=True)

def _key(ip: str, username: str) -> str:
    return f"login_attempts:{ip}:{username}"

if __name__ == "__main__":
    print(_key("10.0.0.7", "alice"))
