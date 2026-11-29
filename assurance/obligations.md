# Example obligations

| Rule | Evidence | Boundary |
|---|---|---|
| Missing, future or invalid observations are never called fresh | `tests/status.test.mjs`, negative cases | Pure function; not live uptime |
| A stale candidate cannot reuse an older pass | Receipt tree plus strict required branch rules | Administrator must enable repository rules |
| A build never authorizes release | No deployment workflow or secrets | Release remains an owner decision |
