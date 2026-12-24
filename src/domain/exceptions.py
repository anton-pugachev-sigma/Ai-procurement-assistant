class ProcurementError(Exception):
    """Базовое доменное исключение сервиса закупок."""


class ProductNotFoundError(ProcurementError):
    """Товар не найден в стартовом каталоге."""


class ItemNotInPurchaseListError(ProcurementError):
    """Позиция отсутствует в текущем списке закупок."""


class InvalidQuantityError(ProcurementError):
    """Некорректное количество товара."""


class InvalidPriceError(ProcurementError):
    """Некорректная цена товара."""


class UnitMismatchError(ProcurementError):
    """Несоответствие единицы измерения товара."""
