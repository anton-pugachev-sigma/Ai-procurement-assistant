# Build Log — AI Procurement Assistant

Журнал фактического прогресса и наблюдаемых результатов проверок по фазам. Планы не считаются доказательством выполнения до реального прогона команд.

## Сводная таблица фаз

| Phase                                | Status      | Branch         | Started    | Completed | Evidence                         | Blockers |
|:-------------------------------------|:------------|:---------------|:-----------|:----------|:---------------------------------|:---------|
| Phase 00: Foundation & Harness Setup | In progress | `set_rules_ai` | 2026-12-23 | —         | Pending initial verification run | None     |
| Phase 01: Domain & Business Logic    | Not started | —              | —          | —         | —                                | —        |
| Phase 02: Pydantic AI Agent & Tools  | Not started | —              | —          | —         | —                                | —        |
| Phase 03: AG-UI & CopilotKit UI      | Not started | —              | —          | —         | —                                | —        |
| Phase 04: Verification & README      | Not started | —              | —          | —         | —                                | —        |

## Журнал событий (Append-Only)

### 2026-12-22 — Phase 00: Инициализация контура Harness Engineering
- **Status:** `Not started` → `In progress`
- **Branch:** `set_rules_ai`
- **Authorized scope:** Создание стартовых документов (`AGENTS.md`, `GOALS.md`, `PLANS.md`, `harness/build-log.md`, `harness/build/phase-00-foundation.md`) поверх `python_project_template`.
- **Changes:** Проведена ревью-сессия требований; утверждены 2 доменные модели (`Product`, `PurchaseItem`), явные исключения (`ProductNotFoundError`, `ItemNotInPurchaseListError`, `InvalidQuantityError`, `UnitMismatchError`), единый табличный стандарт вывода и правило самостоятельного написания ≥50% юнит-тестов разработчиком.
- **Verification:** Ожидается установка зависимостей через Poetry и прогон `pytest`, `flake8`, `mypy`.
- **Next action:** Установить зависимости в Poetry, создать структуру папок `src/{domain,services,agent,api}` и выполнить проверку инструментов.
