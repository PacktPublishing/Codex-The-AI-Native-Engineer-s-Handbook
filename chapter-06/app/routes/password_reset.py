from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
from app import limiter
from app.config import settings

router = APIRouter()

class ResetRequest(BaseModel):
    username: str

@router.post("/password-reset")
async def password_reset(request: Request, body: ResetRequest):
    ip = request.client.host
    blocked, retry_after = await limiter.is_blocked(
        ip, body.username, scope="password_reset",
        max_attempts=settings.PASSWORD_RESET_RATE_LIMIT_MAX_ATTEMPTS,
    )
    if blocked:
        raise HTTPException(status_code=429, detail="Too many attempts.",
                            headers={"Retry-After": str(retry_after)})
    await limiter.record_failure(ip, body.username, scope="password_reset",
                                 window_seconds=settings.PASSWORD_RESET_RATE_LIMIT_WINDOW_SECONDS)
    # No reset email is sent in this teaching example.
    return {"status": "ok"}
