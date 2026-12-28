# Data pipeline
- Direct database access is expected here. Do not route pipeline scripts through the backend service layer.
- Every pipeline job must be idempotent: safe to run twice.
- Run pipeline tests with: python -m pytest -q
