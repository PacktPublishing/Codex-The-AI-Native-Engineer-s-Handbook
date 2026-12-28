# Chapter 6 — Task Design and the Daily Engineering Workflow
This self-contained Chapter 2 extension implements the corrected password-reset limiter described in the text. Use the same setup instructions as Chapter 2 (install this chapter's requirements, start a disposable Redis 7 container, run python -m pytest -q). Ten test functions are provided; the test count is not a claim of successful execution. Reset email and real authentication are out of scope. The shared algorithm is pedagogical, with the concurrency limitation documented in Chapter 2.

The printed initial password-reset implementation shares login counters; it is deliberately incorrect and is shown separately as a fragment. The corrected implementation uses a different scope and its own configuration values.
