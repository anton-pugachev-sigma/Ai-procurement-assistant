from decimal import Decimal, InvalidOperation
from typing import Any

from src.domain.exceptions import (
    InvalidQuantityError,
    ItemNotInPurchaseListError,
    UnitMismatchError,
)
from src.services.catalog import Catalog


class Purchase:
    """Сервис управления списком закупок (корзиной) в памяти."""

    def __init__(self, catalog: Catalog | None = None) -> None:
        """Инициализирует корзину со ссылкой на закрытый каталог товаров."""
        if catalog is None:
            catalog = Catalog()
        self.__catalog = catalog
        self.__cart: dict[str, Any] = {
            "items": [],
            "total": Decimal("0.00"),
        }

    @property
    def catalog(self) -> Catalog:
        """Возвращает закрытый каталог товаров, привязанный к корзине."""
        return self.__catalog

    def show_items(self) -> dict[str, Any]:
        """Возвращает текущее состояние корзины (позиции и общую стоимость)."""
        return self.__cart

    def add_item(
        self,
        name: str,
        quantity: Decimal | int | float,
        unit: str | None = None,
    ) -> dict[str, Any]:
        """Добавляет товар из каталога в корзину или увеличивает его количество."""
        product = self.__catalog.get_by_name(name)
        if unit is not None and unit.strip().lower() != product.unit.lower():
            raise UnitMismatchError(
                f"Товар '{product.name}' измеряется в '{product.unit}', получено '{unit}'."
            )
        parsed_quantity = self.parse_quantity(quantity)

        for entry in self.__cart["items"]:
            if entry["product"].good_id == product.good_id:
                entry["quantity"] += parsed_quantity
                entry["price"] = product.price * entry["quantity"]
                self.recalculate_total()
                return self.show_items()

        line_price = product.price * parsed_quantity
        self.__cart["items"].append(
            {
                "product": product,
                "quantity": parsed_quantity,
                "price": line_price,
            }
        )
        self.recalculate_total()
        return self.show_items()

    def recalculate_total(self) -> None:
        """Пересчитывает общую стоимость всех позиций в корзине."""
        total = Decimal("0.00")
        for entry in self.__cart["items"]:
            total += entry["price"]
        self.__cart["total"] = total

    def update_item(
        self,
        name: str,
        quantity: Decimal | int | float,
        unit: str | None = None,
    ) -> None:
        """Обновляет количество существующей позиции в корзине."""
        parsed_quantity = self.parse_quantity(quantity)
        cart = self.show_items()

        for entry in cart["items"]:
            product = entry["product"]
            if product.name.lower() == name.strip().lower():
                if unit is not None and unit.strip().lower() != product.unit.lower():
                    raise UnitMismatchError(
                        f"Товар '{product.name}' измеряется в '{product.unit}', получено '{unit}'."
                    )
                entry["quantity"] = parsed_quantity
                entry["price"] = product.price * entry["quantity"]
                self.recalculate_total()
                return None

        raise ItemNotInPurchaseListError(
            f"Товар '{name}' отсутствует в списке закупок."
        )

    def delete_item(self, name: str) -> None:
        """Удаляет позицию из корзины и пересчитывает общую стоимость."""
        cart = self.show_items()

        for entry in cart["items"]:
            if entry["product"].name.lower() == name.strip().lower():
                cart["items"].remove(entry)
                self.recalculate_total()
                return None

        raise ItemNotInPurchaseListError(
            f"Товар '{name}' отсутствует в списке закупок."
        )

    @staticmethod
    def parse_quantity(quantity: Any) -> Decimal:
        """Проверяет количество и переводит его в положительный Decimal."""
        if isinstance(quantity, bool):
            raise InvalidQuantityError("Количество не может быть булевым значением.")
        try:
            parsed_quantity = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise InvalidQuantityError(f"Некорректное количество: {quantity}") from exc

        if parsed_quantity <= Decimal("0"):
            raise InvalidQuantityError(
                f"Количество должно быть больше нуля: {quantity}"
            )
        return parsed_quantity
