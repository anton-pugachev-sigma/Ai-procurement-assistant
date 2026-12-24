from decimal import ROUND_HALF_UP, Decimal


class Product:
    """Модель товара из каталога."""

    def __init__(
        self,
        good_id: int,
        name: str,
        unit: str,
        quantity: Decimal | int | float = Decimal("0"),
        price: Decimal | int | float = Decimal("0.00"),
    ) -> None:
        """Инициализирует экземпляр товара с базовыми атрибутами."""
        self.__good_id = good_id
        self.__name = name
        self.__unit = unit
        self.__quantity = Decimal(str(quantity))
        self.__price = Decimal(str(price)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

    @property
    def good_id(self) -> int:
        """Возвращает уникальный идентификатор товара."""
        return self.__good_id

    @property
    def name(self) -> str:
        """Возвращает название товара."""
        return self.__name

    @property
    def unit(self) -> str:
        """Возвращает единицу измерения товара."""
        return self.__unit

    @property
    def quantity(self) -> Decimal:
        """Возвращает количество товара."""
        return self.__quantity

    @property
    def price(self) -> Decimal:
        """Возвращает цену за единицу товара."""
        return self.__price
