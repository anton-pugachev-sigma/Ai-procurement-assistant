from typing import Any

from pydantic_ai import RunContext

from src.agent.deps import AgentDeps
from src.domain.exceptions import (
    InvalidQuantityError,
    ItemNotInPurchaseListError,
    ProductNotFoundError,
    UnitMismatchError,
)
from src.domain.product import Product


def format_cart(cart: dict[str, Any]) -> dict[str, Any]:
    """Преобразует корзину с объектами Product и Decimal в словарь для ответа агенту."""
    formatted_items = []
    for index, entry in enumerate(cart["items"], start=1):
        product = entry["product"]
        formatted_items.append(
            {
                "number": index,
                "name": product.name,
                "quantity": str(entry["quantity"]),
                "unit": product.unit,
                "unit_price": str(product.price),
                "total_price": str(entry["price"]),
            }
        )

    return {
        "items": formatted_items,
        "total": str(cart["total"]),
    }


def format_product(product: Product) -> dict[str, Any]:
    """Преобразует объект Product в словарь для ответа агенту."""
    return {
        "good_id": product.good_id,
        "name": product.name,
        "unit": product.unit,
        "price": str(product.price),
    }


def ai_get_by_name(ctx: RunContext[AgentDeps], name: str) -> dict[str, Any] | str:
    """Проверяет наличие товара в стартовом каталоге и возвращает его данные."""
    try:
        product = ctx.deps.catalog.get_by_name(name)
    except ProductNotFoundError as err:
        return str(err)

    return format_product(product)


def ai_show_items(ctx: RunContext[AgentDeps]) -> dict[str, Any]:
    """Возвращает текущий список закупок и общую итоговую стоимость."""
    cart = ctx.deps.purchase.show_items()
    return format_cart(cart)


def ai_add_item(
    ctx: RunContext[AgentDeps],
    name: str,
    quantity: float | int,
    unit: str | None = None,
) -> dict[str, Any] | str:
    """Добавляет товар из каталога в список закупок или увеличивает его количество."""
    try:
        cart = ctx.deps.purchase.add_item(name=name, quantity=quantity, unit=unit)
    except (ProductNotFoundError, UnitMismatchError, InvalidQuantityError) as err:
        return str(err)

    return format_cart(cart)


def ai_update_item(
    ctx: RunContext[AgentDeps],
    name: str,
    quantity: float | int,
    unit: str | None = None,
) -> str | None:
    """Изменяет количество существующей позиции в списке закупок."""
    try:
        ctx.deps.purchase.update_item(name=name, quantity=quantity, unit=unit)
    except (ItemNotInPurchaseListError, UnitMismatchError, InvalidQuantityError) as err:
        return str(err)

    return None


def ai_delete_item(ctx: RunContext[AgentDeps], name: str) -> str | None:
    """Удаляет позицию из списка закупок."""
    try:
        ctx.deps.purchase.delete_item(name=name)
    except ItemNotInPurchaseListError as err:
        return str(err)

    return None
