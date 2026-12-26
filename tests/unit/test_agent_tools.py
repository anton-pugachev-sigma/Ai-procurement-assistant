import pytest

from src.agent.tools import ai_get_by_name, format_cart
from src.domain.exceptions import ProductNotFoundError


def test_format_cart_success(test_purchase) -> None:
    purchase = test_purchase
    cart = purchase.show_items()
    result = format_cart(cart)

    assert type(result) is dict
    assert len(result["items"]) == 2
    assert result["items"][0]["quantity"] == "5"


def test_ai_get_by_name_success(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    result = ai_get_by_name(fake_ctx, "Картофель")
    assert isinstance(result, dict)
    assert result["unit"] == "кг"


def test_ai_get_by_name_returns_product_error(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    result = ai_get_by_name(fake_ctx, "Мяч")
    assert result == 'ProductNotFoundError'


# def test_purchase_add_product_success() -> None:
#     purchase = Purchase()
#     purchase.add_item("Картофель", 5, "кг")
#     result = purchase.add_item("Молоко", 3, "л")
#
#     assert len(result) == 2
#     assert len(result["items"]) == 2
#     assert result["items"][0]["product"].name == "Картофель"
#     assert result["items"][1]["product"].name == "Молоко"
#     assert result["total"] == 620
#
# def test_purchase_add_product_raises_product_error() -> None:
#     purchase = Purchase()
#     with pytest.raises(ProductNotFoundError):
#         purchase.add_item("Футбольный мяч", 5, "кг")
#
#     result = purchase.add_item("Молоко", 3, "л")
#     assert result["items"][0]["product"].name == "Молоко"
