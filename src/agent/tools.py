from typing import Any

from pydantic_ai import RunContext

from src.agent.deps import AgentDeps
from src.domain.exceptions import ProductNotFoundError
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
    except ProductNotFoundError:
        return "ProductNotFoundError"

    return format_product(product)
