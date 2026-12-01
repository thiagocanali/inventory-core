# Transaction boundary

Services use `with unit_of_work() as session:` for a complete business operation.
SQLAlchemy's sessionmaker.begin() owns commit, rollback and session closure.
Repositories receive the session and may flush, but must not commit or open an
independent transaction. Exceptions must propagate outside the transaction
boundary before conversion into HTTP errors.

The unit tests verify delegation and exception propagation. They do not prove
database rollback; PostgreSQL-backed rollback tests are required in phase 03.
The declarative base uses deterministic constraint names for Alembic.

Isolated PostgreSQL 16 CI tests verify actual commit, rollback and negative-stock atomicity, uniqueness of an order actor/idempotency key, and concurrent conditional stock updates. Each test creates its own temporary schema in the disposable GitHub Actions service. No remote database is used.

CI evidence: run https://github.com/thiagocanali/inventory-core/actions/runs/46604057892: Ruff, 11 pytest cases, explicit coverage.py instrumentation and Docker build succeeded. Statement coverage reports 127/127 (100%); this does not imply every endpoint, branch, workflow or concurrency scenario was tested. One non-blocking upstream Starlette/httpx deprecation warning remains.
