import time
import logging
import jwt
import pytest
from fastapi.testclient import TestClient
from tokens import parse_reset_token, parse_reset_token_unchecked_claims
from secure_logging import app

def test_exp_must_be_present(monkeypatch):
    key = "synthetic-test-key-not-for-production-123456789"
    monkeypatch.setenv("RESET_TOKEN_SECRET", key)
    token = jwt.encode({"sub": "alice"}, key, algorithm="HS256")
    assert parse_reset_token_unchecked_claims(token)["sub"] == "alice"
    with pytest.raises(jwt.MissingRequiredClaimError):
        parse_reset_token(token)

def test_expired_token(monkeypatch):
    key = "synthetic-test-key-not-for-production-123456789"
    monkeypatch.setenv("RESET_TOKEN_SECRET", key)
    token = jwt.encode({"sub": "alice", "exp": int(time.time()) - 60}, key, algorithm="HS256")
    with pytest.raises(jwt.ExpiredSignatureError):
        parse_reset_token(token)

def test_sensitive_fields_are_not_logged(monkeypatch, caplog):
    monkeypatch.setenv("LOG_PSEUDONYM_KEY", "synthetic-logging-key")
    with caplog.at_level(logging.INFO, logger="auth"):
        result = TestClient(app).post("/password-reset", json={"username": "alice@example.test", "token": "synthetic-token"})
    assert result.status_code == 200
    assert "user_ref=" in caplog.text
    assert "alice@example.test" not in caplog.text
    assert "synthetic-token" not in caplog.text
