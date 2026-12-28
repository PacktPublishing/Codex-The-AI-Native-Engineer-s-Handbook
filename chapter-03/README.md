# Chapter 3 — Context at Scale
The context-debt example contrasts stale instructions with an updated Redis key. The before/after compression examples and durable repository context are separate snapshots, not simultaneous instructions.
- `debt/context/conventions.md`: deliberately stale.
- `debt/app/limiter.py`: the book's illustrative key example; install Redis's Python client with `python -m pip install -r requirements.txt`, then run `python debt/app/limiter.py` from this folder. It only constructs a client and prints a key; it does not connect to Redis.
- `compression/before/conventions.md` and `compression/after/conventions.md`: compare these files.
- `durable/AGENTS.md` and `durable/context/conventions.md`: copy into a disposable repository based on Chapter 2 to exercise Codex context discovery.
The last-checked date is a placeholder for the date of the actual review. Do not copy stale instructions into a production repository.
