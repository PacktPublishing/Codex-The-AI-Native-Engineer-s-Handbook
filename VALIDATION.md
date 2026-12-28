# Example validation

This companion is based on the supplied pre-final PDFs for Chapters 1–13. Chapters 1, 12 and 13 are conceptual or reflective and do not require standalone code. Some examples are intentionally illustrative or faulty, and supporting synthetic fixtures are identified in the chapter README files.

## Checks completed
- All Python, TOML and JSON files were parsed successfully; shell scripts passed `bash -n`.
- Direct Python checks in the earlier companion draft covered Chapter 7 token expiry and pseudonymous logging, Chapter 8 notification contracts, Chapter 9 review gates and Chapter 11 architecture checks. Those example files are unchanged in this package.
- Chapter 10: the legacy pricing characterization check passed, and the shadow comparison correctly rejected an unexplained mismatch and accepted an exactly approved mismatch using synthetic records.

## Runtime requirements and limitations
- Full pytest suites have not been run in this environment. Install each chapter's dependencies and run the suites as directed by its README. Redis-backed integration tests need a disposable Redis service.
- Codex CLI configuration and orchestration examples have not been exercised against a live Codex session here; follow the chapter instructions with a disposable repository and the appropriate CLI version.
- Chapter 10's supplementary PostgreSQL row-level security demonstration has not been executed against PostgreSQL. It requires a disposable database; it is not a production authentication design.
- Dependency ranges are not a fully verified lockfile. No secrets or real production data are required or supplied.
