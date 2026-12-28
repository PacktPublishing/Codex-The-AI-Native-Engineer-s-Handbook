Last checked: YYYY-MM-DD

## Rate limiting
- Key counters on IP and username together.
  Never use either identifier alone.
- Read limits from application config; never hardcode them.
- Use Redis, never in-memory counters, to share state
  across application instances.
- Return HTTP 429 for blocked login attempts,
  even when the supplied password is correct.
- Test counter isolation for different usernames
  sharing the same IP.
- Verify shared counters across two application
  instances connected to the same Redis server.
