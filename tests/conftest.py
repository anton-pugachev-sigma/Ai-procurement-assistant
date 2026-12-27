from types import SimpleNamespace

import pytest

from src.agent.deps import AgentDeps
from src.domain.product import Product
from src.services.catalog import Catalog
from src.services.purchase import Purchase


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


@pytest.fixture
def test_purchase() -> Purchase:
    purchase = Purchase()
    purchase.add_item("Картофель", 5, "кг")
    purchase.add_item("Молоко", 3, "л")
    return purchase


@pytest.fixture
def test_fake_ctx(test_purchase):
    purchase = test_purchase
    deps = AgentDeps(purchase=purchase)
    fake_ctx = SimpleNamespace(deps=deps)  # type: ignore
    return fake_ctx
