import json
import pytest
from review_gate import passes

@pytest.mark.parametrize("payload,expected", [
    ({"verdict":"PASS","findings":[]}, True),
    ({"verdict":"FAIL","findings":[]}, False),
    ({"verdict":"PASS","findings":["bug"]}, False),
    ({"verdict":"PASS","findings":None}, False),
    ({"verdict":"PASS","findings":[],"extra":1}, False),
])
def test_gate(tmp_path, payload, expected):
    file = tmp_path / "verdict.json"
    file.write_text(json.dumps(payload))
    assert passes(file) is expected

def test_gate_missing_or_malformed(tmp_path):
    file = tmp_path / "verdict.json"
    assert not passes(file)
    file.write_text("{")
    assert not passes(file)
