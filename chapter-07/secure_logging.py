import os
import hmac
import logging
from fastapi import FastAPI
from pydantic import BaseModel

logger = logging.getLogger("auth")
app = FastAPI()

class ResetRequest(BaseModel):
    username: str
    token: str

def user_ref(username: str) -> str:
    key = os.environ["LOG_PSEUDONYM_KEY"].encode()
    return hmac.new(key, username.encode(), "sha256").hexdigest()[:24]

@app.post("/password-reset")
async def password_reset(body: ResetRequest):
    # Simulate a failed reset. No real password reset operation is performed.
    logger.info("failed reset: user_ref=%s", user_ref(body.username))
    return {"ok": False}
