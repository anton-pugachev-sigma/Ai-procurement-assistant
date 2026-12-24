import pytest

from src.domain.exceptions import (
    InvalidQuantityError,
    ProductNotFoundError,
    UnitMismatchError,
)
from src.services.purchase import Purchase


def test_purchase_add_product_success() -> None:
    purchase = Purchase()
    purchase.add_item("Картофель", 5, "кг")
    result = purchase.add_item("Молоко", 3, "л")

    assert len(result) == 2
    assert len(result["items"]) == 2
    assert result["items"][0]["product"].name == "Картофель"
    assert result["items"][1]["product"].name == "Молоко"
    assert result["total"] == 620


def test_purchase_add_product_raises_product_error() -> None:
    purchase = Purchase()
    with pytest.raises(ProductNotFoundError):
        purchase.add_item("Футбольный мяч", 5, "кг")

    result = purchase.add_item("Молоко", 3, "л")
    assert result["items"][0]["product"].name == "Молоко"


def test_purchase_add_product_raises_unit_error() -> None:
    purchase = Purchase()
    with pytest.raises(UnitMismatchError):
        purchase.add_item("Картофель", 5, "л")


def test_purchase_add_product_raises_price_error() -> None:
    purchase = Purchase()
    with pytest.raises(InvalidQuantityError):
        purchase.add_item("Картофель", "много", "кг")  # type: ignore
