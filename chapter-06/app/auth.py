# Teaching stub; never use as real authentication.
class User:
    def __init__(self, username: str):
        self.username = username

    def public_dict(self) -> dict:
        return {"username": self.username}

async def authenticate(username: str, password: str):
    return User(username) if password == "correct-password" else None
