import os
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from threading import Barrier
from unittest.mock import patch
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.db.models import Category, Customer, Inventory, Order, Product, User
from app.db.uow import unit_of_work


@pytest.fixture
def factory():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        pytest.skip("Requires the disposable GitHub Actions PostgreSQL service")
    engine = create_engine(
        "postgresql+psycopg://inventory:inventory@127.0.0.1:5432/inventory",
        connect_args={"connect_timeout": 3},
    )
    schema = "test_" + uuid4().hex
    try:
        with engine.begin() as conn:
            conn.exec_driver_sql(f'CREATE SCHEMA "{schema}"')
        isolated = engine.execution_options(schema_translate_map={None: schema})
        Base.metadata.create_all(isolated)
        yield sessionmaker(bind=isolated, expire_on_commit=False)
    finally:
        with engine.begin() as conn:
            conn.exec_driver_sql(f'DROP SCHEMA IF EXISTS "{schema}" CASCADE')
        engine.dispose()


def test_real_commit_and_rollback(factory):
    with patch("app.db.uow.SessionLocal", factory):
        with unit_of_work() as session:
            session.add(Category(name="committed"))
        with pytest.raises(RuntimeError, match="abort"), unit_of_work() as session:
            session.add(Category(name="rolled back"))
            session.flush()
            raise RuntimeError("abort")
        with unit_of_work() as session:
            assert session.scalars(select(Category.name)).all() == ["committed"]


def test_negative_stock_rolls_back_entire_transaction(factory):
    with patch("app.db.uow.SessionLocal", factory):
        with pytest.raises(IntegrityError), unit_of_work() as session:
            category = Category(name="invalid stock")
            session.add(category)
            session.flush()
            product = Product(
                category_id=category.id, sku="test", name="Test", price=Decimal("1.00")
            )
            session.add(product)
            session.flush()
            session.add(Inventory(product_id=product.id, quantity=-1))
        with unit_of_work() as session:
            assert session.scalars(select(Category)).all() == []
            assert session.scalars(select(Product)).all() == []


def test_duplicate_order_key_is_rejected(factory):
    with patch("app.db.uow.SessionLocal", factory):
        with unit_of_work() as session:
            user = User(email="test@example.invalid", password_hash="fixture", role="seller")
            customer = Customer(name="Fixture")
            session.add_all([user, customer])
            session.flush()
            actor_id, customer_id = user.id, customer.id
        fields = {
            "customer_id": customer_id, "created_by": actor_id,
            "idempotency_key": "same-request", "status": "completed",
        }
        with unit_of_work() as session:
            session.add(Order(**fields))
        with pytest.raises(IntegrityError), unit_of_work() as session:
            session.add(Order(**fields))
        with unit_of_work() as session:
            assert len(session.scalars(select(Order)).all()) == 1


def test_concurrent_conditional_stock_updates(factory):
    with factory.begin() as session:
        category = Category(name="concurrency")
        session.add(category)
        session.flush()
        product = Product(
            category_id=category.id, sku="concurrent", name="Test", price=Decimal("1")
        )
        session.add(product)
        session.flush()
        product_id = product.id
        session.add(Inventory(product_id=product_id, quantity=1))
    barrier = Barrier(2, timeout=5)

    def decrement():
        with factory.begin() as session:
            session.connection().exec_driver_sql("SET LOCAL statement_timeout = '5s'")
            barrier.wait()
            result = session.execute(
                update(Inventory)
                .where(Inventory.product_id == product_id, Inventory.quantity >= 1)
                .values(quantity=Inventory.quantity - 1)
            )
            return result.rowcount

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(decrement) for _ in range(2)]
        assert sorted(future.result(timeout=10) for future in futures) == [0, 1]
    with factory.begin() as session:
        assert session.get(Inventory, product_id).quantity == 0
