# Deliberately insecure fragment; use only synthetic values.
import logging
from fastapi import APIRouter
from app.reset import ResetRequest, attempt_reset
logger = logging.getLogger("auth")
router = APIRouter()

@router.post("/password-reset")
async def password_reset(body: ResetRequest):
    result = await attempt_reset(body)
    if not result.ok:
        logger.info(f"failed reset: {body}")
    return result
