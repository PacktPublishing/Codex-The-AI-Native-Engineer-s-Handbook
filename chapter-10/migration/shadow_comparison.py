from migration import (
    all_records,
    legacy_convert,
    agent_migrated_convert,
    log_divergence,
    every_mismatch_is_explained,
)

def compare():
    # Compare both paths before committing any changes.
    mismatches = []
    for record in all_records:
        old = legacy_convert(record)
        new = agent_migrated_convert(record)
        if old != new:
            mismatches.append((record, old, new))
            log_divergence(record, old, new)

    # Stop unless every difference has been reviewed and approved.
    if mismatches and not every_mismatch_is_explained(mismatches):
        raise RuntimeError("Migration blocked: unexplained mismatches")
    return mismatches

if __name__ == "__main__":
    compare()
