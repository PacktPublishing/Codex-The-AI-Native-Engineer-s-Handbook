# Chapter 10 — Real Engineering: Five Case Studies
These examples are teaching artifacts, not the original production systems.
- **Greenfield:** `greenfield/AGENTS.md` is a repository instruction template, not a medical application.
- **Legacy:** `legacy/legacy_pricing.py` is a synthetic helper that reproduces the printed 89.99 characterization result. Run `cd legacy && python -m pytest -q` after installing pytest.
- **Migration:** `migration/migration.py` supplies synthetic records and helper functions for the book's shadow comparison. Run `cd migration && python shadow_comparison.py` to see an unexplained mismatch block the migration, or `python -m pytest -q` to test the guard. No data is committed. The JSON-like records are synthetic; never log sensitive production data this way.
- **Incident response:** `incident/AGENTS.md` is a security instruction template. The optional supplementary PostgreSQL 16 demonstration in `incident/rls_demo.sql` uses test-only rows, a restricted role and a transaction rolled back at the end. Use a disposable database with a role allowed to create roles; do not use production.
- **Engineering economics:** no executable listing is needed.

Install pytest with `python -m pip install -r requirements.txt`. Run the test suites in their respective directories. These synthetic helpers were added to make the printed snippets self-contained; they are not historical source code.
