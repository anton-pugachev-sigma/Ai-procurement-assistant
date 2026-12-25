from decimal import Decimal

from src.domain.exceptions import InvalidPriceError, InvalidQuantityError


class Product:
    """Модель товара из каталога."""

    __next_id: int = 1

    def __init__(
        self,
        name: str,
        unit: str,
        quantity: Decimal | int | float = Decimal("0"),
        price: Decimal | int | float = Decimal("0.00"),
    ) -> None:
        """Инициализирует экземпляр товара с автогенерируемым good_id."""
        parsed_quantity = Decimal(str(quantity))
        if parsed_quantity < 0:
            raise InvalidQuantityError("Количество товара не может быть отрицательным.")

        parsed_price = Decimal(str(price))
        if parsed_price < 0:
            raise InvalidPriceError("Цена товара не может быть отрицательной.")

        self.__good_id = Product.__next_id
        Product.__next_id += 1
        self.__name = name
        self.__unit = unit
        self.__quantity = parsed_quantity
        self.__price = parsed_price

    @classmethod
    def reset_id_counter(cls) -> None:
        """Сбрасывает счётчик генерации good_id в исходное значение 1."""
        cls.__next_id = 1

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
