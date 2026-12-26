import pytest

from src.agent.tools import ai_get_by_name, format_cart, ai_show_items, ai_add_item


def test_format_cart_success(test_purchase) -> None:
    purchase = test_purchase
    cart = purchase.show_items()
    result = format_cart(cart)

    assert type(result) is dict
    assert len(result["items"]) == 2
    assert result["items"][0]["quantity"] == "5"


def test_ai_get_by_name_success(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    result = ai_get_by_name(fake_ctx, "Картофель")
    assert isinstance(result, dict)
    assert result["unit"] == "кг"


def test_ai_get_by_name_returns_product_error(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    result = ai_get_by_name(fake_ctx, "Мяч")
    assert result == "Товар 'Мяч' не найден в каталоге."


def test_ai_show_items_success(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    cart = format_cart(fake_ctx.deps.purchase.show_items())
    result = ai_show_items(fake_ctx)

    assert result == cart
    assert len(result) == 2


def test_ai_add_item_success(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    cart = ai_add_item(fake_ctx, "Картофель", 5, "кг")
    assert isinstance(cart, dict)
    assert cart['items'][0]['name'] == 'Картофель'


def test_ai_add_returns_unit_error(test_fake_ctx) -> None:
    fake_ctx = test_fake_ctx
    cart = ai_add_item(fake_ctx, "Картофель", 5, "л")
    assert cart == "Товар 'Картофель' измеряется в 'кг', получено 'л'."