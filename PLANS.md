# PLANS.md — План разработки по фазам

- [ ] **Phase 00 — Foundation & Harness Setup:** создание репозитория из `python_project_template`, добавление `AGENTS.md`, `GOALS.md`, `PLANS.md`, `harness/`, установка зависимостей в Poetry и проверка базовых линтеров/тестов.
- [ ] **Phase 01 — Domain Models & Business Logic (TDD):** реализация `src/domain/` (`Product`, `PurchaseItem`, доменные исключения) и `src/services/` (`CatalogService`, `PurchaseService` с расчётами `Decimal`, валидацией и изоляцией сессий) + юнит-тесты на `Pytest` (**разработчик пишет минимум 50% юнит-тестов самостоятельно**).
- [ ] **Phase 02 — Pydantic AI Agent & Tools:** реализация `src/agent/` (системный промпт со стандартом табличного вывода, `AgentDeps`, 5 серверных tools, уточняющие вопросы, частичное выполнение) + тесты на `Pytest` с `FunctionModel`/`TestModel` без обращения к внешнему API.
- [ ] **Phase 03 — AG-UI Endpoint & CopilotKit Integration:** подключение `AGUIAdapter` в `src/api/`, запуск стандартного фронтенда CopilotKit Quickstart, ручной прогон всех 7 сценариев из ТЗ в браузере.
- [ ] **Phase 04 — Final Verification & Documentation:** финальный прогон `pytest`, `mypy`, `flake8`, `black`, `isort`, обновление `README.md` с пошаговой инструкцией запуска и фиксация итогов в `harness/build-log.md`.
