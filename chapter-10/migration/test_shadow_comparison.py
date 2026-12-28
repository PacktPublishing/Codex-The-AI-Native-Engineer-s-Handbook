import pytest
from migration import all_records, legacy_convert, agent_migrated_convert, approved_mismatches
from shadow_comparison import compare

def test_unexplained_mismatch_blocks():
    with pytest.raises(RuntimeError, match="unexplained mismatches"):
        compare()

def test_reviewed_exact_mismatch_can_pass():
    record = all_records[1]
    approved = (record["id"], legacy_convert(record), agent_migrated_convert(record))
    approved_mismatches.add(approved)
    try:
        assert len(compare()) == 1
    finally:
        approved_mismatches.remove(approved)
