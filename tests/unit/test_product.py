from src.domain.product import Product


def test_product_create_success() -> None:
    product = Product(1, 'Картофель', 'кг', 0, 70)
    assert product.good_id == 1
    assert product.name == 'Картофель'
    assert product.unit == 'кг'