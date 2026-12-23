from sqlalchemy.orm import configure_mappers

from app.db import models
from app.db.base import Base


def test_domain_metadata():
    configure_mappers()
    assert models.Inventory.__table__.primary_key.columns.keys() == ["product_id"]
    assert set(Base.metadata.tables) == {
        "users", "customers", "categories", "products", "inventory",
        "orders", "order_items", "stock_movements",
    }
