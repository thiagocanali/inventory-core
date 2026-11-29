from unittest.mock import patch

import pytest

from app.db.uow import unit_of_work


def test_unit_of_work_yields_session():
    with patch("app.db.uow.SessionLocal") as factory:
        with unit_of_work() as session:
            assert session is factory.begin.return_value.__enter__.return_value
        factory.begin.return_value.__exit__.assert_called_once_with(None, None, None)


def test_unit_of_work_propagates_error():
    with patch("app.db.uow.SessionLocal") as factory:
        factory.begin.return_value.__exit__.return_value = False
        with pytest.raises(ValueError, match="invalid operation"):
            with unit_of_work():
                raise ValueError("invalid operation")
        assert factory.begin.return_value.__exit__.call_args.args[0] is ValueError
