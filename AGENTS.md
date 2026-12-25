# AGENTS.md — AI Procurement Assistant (АвтоСнаб)

## Назначение репозитория
Сервис ИИ-ассистента для управления B2B-закупками (HoReCa): поиск товаров в стартовом каталоге, формирование списка закупок, изменение количества, удаление позиций и расчёт итоговой стоимости.

## Технологический стек и инструменты
- **Язык:** Python 3.13, управление зависимостями через Poetry (`pyproject.toml`).
- **Агентский слой:** Pydantic AI (`google-gla` / Gemini) + протокол AG-UI / CopilotKit.
- **Качество кода:** Pytest (`pytest-cov`), Flake8, Black, isort, Mypy (строгая типизация).

## Архитектурные границы (строго соблюдать)
1. `src/domain/` — доменная модель `Product` (`src/domain/product.py`) и доменные исключения (`src/domain/exceptions.py`: `ProcurementError`, `ProductNotFoundError`, `ItemNotInPurchaseListError`, `InvalidQuantityError`, `InvalidPriceError`, `UnitMismatchError`). Никаких зависимостей от LLM, HTTP или UI.
2. `src/services/` — бизнес-логика (`Catalog`, `Purchase`), хранение текущего списка закупок в памяти (in-memory) и денежные расчёты через `Decimal`. Основные методы `Purchase`: `add_item`, `update_item`, `delete_item`, `show_items`, `parse_quantity`, `recalculate_total`. Никаких зависимостей от `pydantic-ai` и FastAPI.
3. `src/agent/` — конфигурация Pydantic AI, системный промпт (форматирование ответа в Markdown-таблицу), `AgentDeps` и `@agent.tool` (тонкая обёртка над `services/`).
4. `src/api/` — FastAPI-эндпоинты и `AGUIAdapter` для связи с CopilotKit.
5. `tests/` — автоматизированные тесты (`unit/` и `integration/`), запускаемые без сети и API-ключей.

## Правила работы (Harness Workflow)
- **Роли:** ИИ предлагает архитектуру, планы и код; человек выступает ревьювером и утверждает переход между фазами.
- **Пофазное выполнение:** перед началом работы читай `PLANS.md` и файл текущей фазы в `harness/build/`. Выполняй строго одну фазу за раз.
- **TDD:** любая новая бизнес-логика в `src/services/` начинается с падающего теста в `tests/` (Red -> Green -> Refactor).
- **Инвариант расчётов:** LLM никогда не считает суммы самостоятельно; все вычисления выполняются в Python через `Decimal`. **Разработчик пишет минимум 50% юнит-тестов самостоятельно**, задавая жёсткие контракты для кода ИИ.
- **Стиль кода:** использовать полные, читаемые имена переменных без сокращений (например, `parsed_quantity` вместо `qty`), не использовать ведущие подчёркивания в именах методов.
- **Фиксация доказательств:** после проверки фазы реальные результаты запусков команд записываются в `harness/build-log.md`.
