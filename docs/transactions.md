# Transaction boundary

Services use `with unit_of_work() as session:` for a complete business operation.
SQLAlchemy's sessionmaker.begin() owns commit, rollback and session closure.
Repositories receive the session and may flush, but must not commit or open an
independent transaction. Exceptions must propagate outside the transaction
boundary before conversion into HTTP errors.

The unit tests verify delegation and exception propagation. They do not prove
database rollback; PostgreSQL-backed rollback tests are required in phase 03.
The declarative base uses deterministic constraint names for Alembic.

Added isolated PostgreSQL CI tests for actual commit, rollback and negative-stock atomicity.
Each test uses a unique temporary schema on the existing local CI service only.
CI evidence pending; idempotency and concurrency coverage remain outstanding.
