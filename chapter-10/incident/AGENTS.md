## Data access and security

- Enforce user-data isolation through database policies.
- Never rely solely on application-level user filters.
- User requests must use a restricted database role subject to row-level security (RLS).
- Reserve privileged migration credentials for migrations; never use them to serve user requests.
- Deny access when authenticated user context is missing.
- Maintain regression tests for cross-user access.
