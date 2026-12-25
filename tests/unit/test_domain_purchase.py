import pytest

from src.domain.exceptions import (
    InvalidQuantityError,
    ItemNotInPurchaseListError,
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


def test_purchase_update_product_success(test_purchase) -> None:
    purchase = test_purchase
    purchase.update_item("Картофель", 10, "кг")
    result = purchase.show_items()
    assert result["items"][0]["quantity"] == 10


def test_purchase_update_product_raises_item_error(test_purchase) -> None:
    purchase = test_purchase
    with pytest.raises(ItemNotInPurchaseListError):
        purchase.update_item("Мяч", 10, "кг")


def test_purchase_delete_product_success(test_purchase) -> None:
    purchase = test_purchase
    purchase.delete_item("Картофель")
    result = purchase.show_items()
    for item in result["items"]:
        assert item["product"].name != "Картофель"
    assert len(result["items"]) == 1


def test_purchase_delete_raises_item_error() -> None:
    purchase = Purchase()
    with pytest.raises(ItemNotInPurchaseListError):
        purchase.delete_item("Картофель")
