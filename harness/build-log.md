# Build Log — AI Procurement Assistant

Журнал фактического прогресса и наблюдаемых результатов проверок по фазам. Планы не считаются доказательством выполнения до реального прогона команд.

## Сводная таблица фаз

| Phase                                | Status      | Branch                          | Started    | Completed  | Evidence                                                   | Blockers |
|:-------------------------------------|:------------|:--------------------------------|:-----------|:-----------|:-----------------------------------------------------------|:---------|
| Phase 00: Foundation & Harness Setup | Done        | `set_rules_ai`                  | 2026-12-23 | 2026-12-23 | Poetry env, `pytest`, linters configured                   | None     |
| Phase 01: Domain & Business Logic    | Done        | `feat/phase-01-domain-services` | 2026-12-24 | 2026-12-25 | `exceptions`, `Product`, `Catalog`, `Purchase`, unit tests | None     |
| Phase 02: Pydantic AI Agent & Tools  | Not started | —                               | —          | —          | —                                                          | —        |
| Phase 03: AG-UI & CopilotKit UI      | Not started | —                               | —          | —          | —                                                          | —        |
| Phase 04: Verification & README      | Not started | —                               | —          | —          | —                                                          | —        |

## Журнал событий (Append-Only)

### 2026-12-23 — Phase 00: Инициализация контура Harness Engineering
- **Status:** `Not started` → `In progress`
- **Branch:** `set_rules_ai`
- **Authorized scope:** Создание стартовых документов (`AGENTS.md`, `GOALS.md`, `PLANS.md`, `harness/build-log.md`, `harness/build/phase-00-foundation.md`) поверх `python_project_template`.
- **Changes:** Проведена ревью-сессия требований; утверждены 2 доменные модели (`Product`, `PurchaseItem`), явные исключения (`ProductNotFoundError`, `ItemNotInPurchaseListError`, `InvalidQuantityError`, `UnitMismatchError`), единый табличный стандарт вывода и правило самостоятельного написания ≥50% юнит-тестов разработчиком.
- **Verification:** Ожидается установка зависимостей через Poetry и прогон `pytest`, `flake8`, `mypy`.
- **Next action:** Установить зависимости в Poetry, создать структуру папок `src/{domain,services,agent,api}` и выполнить проверку инструментов.

### 2026-12-25 — Phase 01: Реализация доменного слоя и бизнес-логики (TDD)
- **Status:** `In progress` → `Done`
- **Branch:** `feat/phase-01-domain-services`
- **Authorized scope:** Реализация `src/domain/exceptions.py`, `src/domain/product.py`, `src/services/catalog.py`, `src/services/purchase.py` без зависимостей от LLM/HTTP и покрытие юнит-тестами по TDD.
- **Changes:**
  - Реализованы доменные исключения (`ProcurementError`, `ProductNotFoundError`, `ItemNotInPurchaseListError`, `InvalidQuantityError`, `InvalidPriceError`, `UnitMismatchError`).
  - Реализована модель `Product` с автоинкрементом `good_id` и валидацией через `Decimal`.
  - Реализован закрытый стартовый `Catalog` (5 позиций: Картофель, Молоко, Сахар, Морковь, Рис) с поиском `get_by_name`.
  - Реализован in-memory сервис `Purchase` с методами `show_items`, `add_item`, `update_item`, `delete_item`, `parse_quantity`, `recalculate_total` и покрытием тестами разработчика (≥50%).
- **Verification:** Прогон `poetry run pytest` и проверок качества кода (`flake8`, `black`, `isort`, `mypy`) перед закрытием ветки.
- **Next action:** Зафиксировать изменения в Git и перейти к `Phase 02` (Pydantic AI Agent & Tools).
