# Build Log — AI Procurement Assistant

Журнал фактического прогресса и наблюдаемых результатов проверок по фазам. Планы не считаются доказательством выполнения до реального прогона команд.

## Сводная таблица фаз

| Phase                                | Status      | Branch                               | Started    | Completed  | Evidence                                                     | Blockers |
|:-------------------------------------|:------------|:-------------------------------------|:-----------|:-----------|:-------------------------------------------------------------|:---------|
| Phase 00: Foundation & Harness Setup | Done        | `set_rules_ai`                       | 2026-12-23 | 2026-12-23 | Poetry env, `pytest`, linters configured                     | None     |
| Phase 01: Domain & Business Logic    | Done        | `feat/phase-01-domain-services`      | 2026-12-24 | 2026-12-25 | `exceptions`, `Product`, `Catalog`, `Purchase`, unit tests   | None     |
| Phase 02: Pydantic AI Agent & Tools  | Done        | `feat/phase-02-pydantic-ai`          | 2026-12-25 | 2026-12-26 | `AgentDeps`, `tools`, `prompts`, `product_agent`, unit tests | None     |
| Phase 03: AG-UI & CopilotKit UI      | Done        | `feat/phase-03-ag-ui-and-copilot-ui` | 2026-12-27 | 2026-12-27 | FastAPI `AGUIAdapter`, `tests/integration/test_api.py`, UI   | None     |
| Phase 04: Verification & README      | Done        | `develop` → `main`                   | 2026-12-27 | 2026-12-27 | `README.md`, `coverage.txt` (97%), screencast, `main` merged | None     |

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


### 2026-12-25 — Phase 02: Старт разработки Pydantic AI Agent & Tools
- **Status:** `Not started` → `In progress`
- **Branch:** `feat/phase-02-pydantic-ai`
- **Authorized scope:** Проектирование и реализация `src/agent/` (`AgentDeps`, системный промпт, 5 серверных `@agent.tool` поверх `Catalog` и `Purchase`) и офлайн-тестов с `FunctionModel` / `TestModel`.
- **Changes:** Создан план фазы `harness/build/phase-02-pydantic-ai.md` и зафиксирована ветка `feat/phase-02-pydantic-ai`.
- **Verification:** Ожидается реализация модуля `src/agent/` по TDD и прогон `pytest`, `flake8`, `black`, `isort`, `mypy`.
- **Next action:** Согласовать структуру `src/agent/`, разобрать механику `Pydantic AI` и написать первый Red-тест на инструменты агента.


### 2026-12-26 — Phase 02: Завершение Pydantic AI Agent & Tools
- **Status:** `In progress` → `Done`
- **Branch:** `feat/phase-02-pydantic-ai`
- **Authorized scope:** Завершение `src/agent/` (`deps.py`, `tools.py`, `prompts.py`, `agent.py`) и покрытие юнит-тестами (`tests/unit/test_agent_tools.py`, `tests/unit/test_agent.py`).
- **Changes:**
  - Реализован контейнер зависимостей `AgentDeps` (`Catalog` + изолированный `Purchase`).
  - Реализованы и покрыты тестами 5 серверных инструментов (`ai_get_by_name`, `ai_show_items`, `ai_add_item`, `ai_update_item`, `ai_delete_item`) с перехватом доменных исключений и сериализацией `Decimal`.
  - Утверждён `SYSTEM_PROMPT` с запретом самостоятельных расчётов/валидации на стороне LLM, частичным выполнением запросов и компактной 3-колоночной таблицей (`Товар | Количество | Сумма`).
  - Собрана конфигурация `product_agent` с моделью по умолчанию `google-gla:gemini-3.1-flash-lite` и покрыта офлайн-тестами (`TestModel`, `FunctionModel`, изоляция двух сессий).
- **Verification:** Прогон `poetry run pytest` и проверок качества кода (`flake8`, `black`, `isort`, `mypy`) перед переходом к веб-слою.
- **Next action:** Зафиксировать изменения ветки `feat/phase-02-pydantic-ai` в Git и перейти к `Phase 03` (FastAPI + `AGUIAdapter` и интеграция с CopilotKit).


### 2026-12-27 — Phase 03: Веб-адаптер FastAPI (AG-UI) и интеграция с CopilotKit UI
- **Status:** `In progress` → `Done`
- **Branch:** `feat/phase-03-ag-ui-and-copilot-ui`
- **Authorized scope:** Реализация `src/api/main.py` (`POST /` через `AGUIAdapter.dispatch_request`, `GET /health`, изоляция сессий по `threadId` в RAM, CORS), интеграционный тест `tests/integration/test_api.py` и проверка в стандартном чате CopilotKit.
- **Changes:**
  - Реализовано FastAPI-приложение `src/api/main.py` с маршрутами `GET /health` и `POST /` поверх `AGUIAdapter`.
  - Реализовано хранение изолированных сессий `AgentDeps` в оперативной памяти по `threadId` без БД.
  - Написан и пройден интеграционный тест `tests/integration/test_api.py` через `TestClient` и `TestModel`.
  - Поднят стандартный фронтенд CopilotKit (`Next.js`) и выполнена сквозная проверка сценариев в браузере.
- **Verification:** Успешный прогон `black .`, `isort .`, `mypy .`, `flake8` и `pytest`, а также ручная E2E-проверка в браузере.
- **Next action:** Зафиксировать изменения ветки `feat/phase-03-ag-ui-and-copilot-ui` в Git, влить в `develop` и перейти к `Phase 04` (финальный `README.md` и скринкаст).


### 2026-12-27 — Phase 04: Финальная верификация, скринкаст и README.md
- **Status:** `Not started` → `Done`
- **Branch:** `develop` → `main`
- **Authorized scope:** Оформление итогового `README.md`, генерация `coverage.txt`, запись демонстрационного скринкаста, финальный прогон тестов и линтеров, слияние в `main`.
- **Changes:**
  - Оформлен финальный `README.md` с архитектурой, инструкцией запуска FastAPI и стандартного UI CopilotKit, примером использования и отметкой по затраченному времени.
  - Сформирован отчёт о покрытии тестами `coverage.txt` (97%) и записан демонстрационный скринкаст работы ассистента в браузере и прогона тестов.
- **Verification:** Все проверки (`pytest --cov=src`, `mypy .`, `flake8 .`, `black --check .`, `isort --check .`) пройдены успешно.
- **Next action:** Сдача ссылки на репозиторий и видео-демонстрацию.
