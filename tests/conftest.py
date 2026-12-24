import pytest
from src.domain.product import Product
from src.services.catalog import Catalog

@pytest.fixture
def catalog() -> Catalog:
    potato = Product(1, 'Картофель', 'кг', 0, 70)
    milk = Product(2, "Молоко", "л", 0, 90)
    sugar = Product(3, "Сахар", "кг", 0, 90)
    carrot = Product(4, "Морковь", "кг", 0, 60)
    rice = Product(5, "Рис", "кг", 0, 110)
    products = {
        'Картофель': potato,
        'Молоко': milk,
        'Сахар': sugar,
        'Морковь': carrot,
        'Рис': rice
    }
    catalog = Catalog(products)
    return catalog

