from decimal import Decimal

from src.domain.exceptions import ProductNotFoundError
from src.domain.product import Product


def default_products() -> dict[str, Product]:
    """Создаёт словарь стартовых товаров каталога по умолчанию."""
    items = [
        Product(
            good_id=1,
            name="Картофель",
            unit="кг",
            quantity=Decimal("0"),
            price=Decimal("70.00"),
        ),
        Product(
            good_id=2,
            name="Молоко",
            unit="л",
            quantity=Decimal("0"),
            price=Decimal("90.00"),
        ),
        Product(
            good_id=3,
            name="Сахар",
            unit="кг",
            quantity=Decimal("0"),
            price=Decimal("90.00"),
        ),
        Product(
            good_id=4,
            name="Морковь",
            unit="кг",
            quantity=Decimal("0"),
            price=Decimal("60.00"),
        ),
        Product(
            good_id=5,
            name="Рис",
            unit="кг",
            quantity=Decimal("0"),
            price=Decimal("110.00"),
        ),
    ]
    products = {
        "Картофель": items[0],
        "Молоко": items[1],
        "Сахар": items[2],
        "Морковь": items[3],
        "Рис": items[4],
    }
    return products


class Catalog:
    """Закрытый стартовый каталог товаров."""

    def __init__(self, products: dict[str, Product] | None = None) -> None:
        """Инициализирует каталог переданным словарём товаров или списком по умолчанию."""
        if products is None:
            products = default_products()
        self.__products = {}
        for key, product in products.items():
            self.__products[key.strip().lower()] = product

    @property
    def products(self) -> dict[str, Product]:
        """Возвращает словарь товаров каталога."""
        return self.__products

    def get_by_name(self, name: str) -> Product:
        """Находит товар в каталоге по названию без учёта регистра."""
        normalized = name.strip().lower()
        if normalized not in self.__products:
            raise ProductNotFoundError(f"Товар '{name}' не найден в каталоге.")
        return self.__products[normalized]
