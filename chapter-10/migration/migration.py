"""Synthetic data and helpers; no production data is read or changed."""
from datetime import datetime, timezone

all_records = [
    {"id": 1, "timestamp": "2024-01-01T10:00:00+00:00"},
    {"id": 2, "timestamp": "2024-01-01T10:00:00"},
]

def legacy_convert(record):
    value = datetime.fromisoformat(record["timestamp"])
    # The legacy format interprets naive timestamps as UTC for this fixture.
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc).isoformat()

def agent_migrated_convert(record):
    value = datetime.fromisoformat(record["timestamp"])
    # Deliberate bug for the exercise: a naive value is not normalized.
    return value.isoformat() if value.tzinfo is None else value.astimezone(timezone.utc).isoformat()

def log_divergence(record, old, new):
    print(f"Synthetic record {record['id']}: {old!r} != {new!r}")

# No discrepancies are approved by default. Approval binds the exact three values.
approved_mismatches = set()

def every_mismatch_is_explained(mismatches):
    return all((record["id"], old, new) in approved_mismatches
               for record, old, new in mismatches)
