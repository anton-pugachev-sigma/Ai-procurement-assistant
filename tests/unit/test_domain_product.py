import pytest

from src.domain.exceptions import InvalidPriceError, InvalidQuantityError
from src.domain.product import Product


def test_product_create_success() -> None:
    Product.reset_id_counter()
    product = Product("Картофель", "кг", 0, 70)
    assert product.good_id == 1
    assert product.name == "Картофель"
    assert product.unit == "кг"


def test_product_raises_quantity_error() -> None:
    with pytest.raises(InvalidQuantityError):
        _ = Product("Картофель", "кг", -1, 70)


def test_product_raises_price_error() -> None:
    with pytest.raises(InvalidPriceError):
        _ = Product("Картофель", "кг", 0, -70)
