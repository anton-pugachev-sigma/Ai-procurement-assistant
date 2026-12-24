import pytest

from src.domain.product import Product
from src.services.catalog import Catalog


@pytest.fixture
def catalog() -> Catalog:
    Product.reset_id_counter()
    potato = Product("Картофель", "кг", 0, 70)
    milk = Product("Молоко", "л", 0, 90)
    sugar = Product("Сахар", "кг", 0, 90)
    carrot = Product("Морковь", "кг", 0, 60)
    rice = Product("Рис", "кг", 0, 110)
    products = {
        "Картофель": potato,
        "Молоко": milk,
        "Сахар": sugar,
        "Морковь": carrot,
        "Рис": rice,
    }
    catalog = Catalog(products)
    return catalog
