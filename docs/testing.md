# Testing strategy

- `pytest -m "not integration"` runs fast tests that do not need PostgreSQL.
- `pytest -m integration` runs tests against a real PostgreSQL instance.
- `pytest` runs both. CI provisions PostgreSQL 16 and sets `DATABASE_URL` explicitly.
- Readiness is separately tested with a mocked connection (response contract) and a real connection (database availability).
- Do not replace PostgreSQL with SQLite for transactional or concurrency tests.
- A green health check is not evidence that stock transactions or concurrency are correct: these domain tests are future work.
