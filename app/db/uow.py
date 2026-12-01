from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy.orm import Session

from app.db.session import SessionLocal


@contextmanager
def unit_of_work() -> Iterator[Session]:
    """Own one transaction; commit on success and roll back on exceptions."""
    with SessionLocal.begin() as session:
        yield session
