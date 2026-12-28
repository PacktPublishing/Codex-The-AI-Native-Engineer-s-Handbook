## Rate limiting
- Use Redis, never in-memory counters.
- Key counters on IP and username together.
- Read rate limits from application config.
- Return HTTP 429 for blocked login attempts.
