import os
import jwt

def parse_reset_token_unchecked_claims(token: str) -> dict:
    """Deliberately flawed: exp and sub are not required."""
    return jwt.decode(token, os.environ["RESET_TOKEN_SECRET"], algorithms=["HS256"])

def parse_reset_token(token: str) -> dict:
    return jwt.decode(token, os.environ["RESET_TOKEN_SECRET"],
                      algorithms=["HS256"], options={"require": ["exp", "sub"]})
