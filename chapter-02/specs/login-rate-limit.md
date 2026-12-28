# Login rate limiting
- Count failed attempts only; a successful unblocked login clears the count.
- Key by client IP and username. Redis shares state across instances.
- Fixed 15-minute window beginning with first failure; five failed attempts permitted.
- Block subsequent attempts with HTTP 429 and Retry-After; malformed requests return 422; bad credentials return 401.
- Preserve existing successful response and authentication signature.
- Read limits from settings. No in-memory counters.
- Verify malformed requests, sixth failure, successful login/reset, independent usernames and existing regression tests.
