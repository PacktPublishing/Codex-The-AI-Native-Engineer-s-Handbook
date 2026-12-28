# Backend
- Never call the database directly from a route handler. Always go through the service layer in app/services/.
- Route handlers stay thin: parse, call a service, return.
- Run backend tests with: python -m pytest -q
