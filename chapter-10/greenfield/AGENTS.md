## What this is
A risk-screening service. Diagnosis-stage only.
It never recommends treatment.

## Conventions
- Python + FastAPI. Routes stay thin; logic lives in app/services/.
- All config comes from settings. No magic numbers.
- Every endpoint ships with a test in tests/, following the existing pattern.
- Run tests with: python -m pytest -q

## Never
- Never expose the internal knowledge base in a user-facing response.
