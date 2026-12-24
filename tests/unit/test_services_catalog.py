import pytest

from src.domain.exceptions import ProductNotFoundError


def test_catalog_get_by_name_success(catalog) -> None:
    catalog_goods = catalog
    potato = catalog_goods.get_by_name("Картофель")
    milk = catalog_goods.get_by_name("Молоко")
    assert potato.name == "Картофель"
    assert milk.name == "Молоко"


def test_catalog_get_by_name_raises_product_error(catalog) -> None:
    catalog_goods = catalog
    with pytest.raises(ProductNotFoundError):
        _ = catalog_goods.get_by_name("Апельсин")
