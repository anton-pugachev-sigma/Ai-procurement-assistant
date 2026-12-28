# AI Procurement Assistant («АвтоСнаб»)

## Описание
B2B ИИ-ассистент отдела закупок для сегмента **HoReCa**, помогающий формировать и редактировать список закупок на естественном языке строго по закрытому стартовому каталогу поставщика. Все проверки данных и денежные расчёты выполняются на стороне Python (`Decimal`), а языковая модель взаимодействует с бизнес-логикой исключительно через серверные инструменты.

## Стек технологий
- **Язык и конфигурация:** Python 3.13, Poetry, python-dotenv
- **ИИ-фреймворк и внешние API:** Pydantic AI (`google-gla:gemini-3.1-flash-lite`), Google Gemini API
- **Интерфейс:** FastAPI, Uvicorn, `AGUIAdapter` (протокол AG-UI для стандартного чата CopilotKit)
- **Тестирование и качество кода:** Pytest, pytest-cov (покрытие 97%), black, isort, flake8, mypy

## Установка
#### Клонируйте репозиторий:
```bash
git clone https://github.com/anton-pugachev-sigma/Ai-procurement-assistant
cd Ai-procurement-assistant
```
#### Установите poetry:
* **Вариант 1 (быстрый):**
```bash
pip install poetry
```
* **Вариант 2 (рекомендуемый):** установите изолированно по [инструкции с официального сайта](https://python-poetry.org).

#### Установите зависимости проекта:
```bash
poetry install
```

## Настройка окружения и инфраструктуры
#### Создайте файл `.env` в корне проекта (по образцу `.env.example`) и заполните необходимые переменные:
```env
GOOGLE_API_KEY=your_google_api_key_here
LLM_MODEL=google-gla:gemini-3.1-flash-lite
```

> **Примечание:** при запуске с территории РФ для доступа к `https://googleapis.com` требуется активный VPN или настроенный `HTTPS_PROXY`. База данных не используется — сессии хранятся в оперативной памяти с изоляцией по `threadId`.

## Запуск приложения
#### 1. Запуск FastAPI-сервера (AG-UI Backend):
```bash
poetry run uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```
Проверка работоспособности сервера: `GET http://localhost:8000/health` → `{"status": "ok"}`.

## Запуск приложения
#### 1. Запуск FastAPI-сервера (AG-UI Backend):
```bash
poetry run uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```
Проверка работоспособности сервера: `GET http://localhost:8000/health` → `{"status": "ok"}`.

#### 2. Подключение стандартного чата CopilotKit (Frontend):
В отдельном клиентском приложении Next.js из официального [Pydantic AI + CopilotKit Quickstart](https://copilotkit.ai):

1. Создайте приложение рядом с папкой бэкенда и установите пакеты CopilotKit:
   ```bash
   npx create-next-app@latest my-copilot-app --yes
   cd my-copilot-app
   npm install @copilotkit/react-ui @copilotkit/react-core @copilotkit/runtime @ag-ui/client
   ```

2. Создайте маршрут `app/api/copilotkit/[[...slug]]/route.ts` для проксирования запросов на FastAPI (`http://localhost:8000/`):
   ```typescript
   import {
     CopilotRuntime,
     createCopilotRuntimeHandler,
   } from "@copilotkit/runtime/v2";
   import { HttpAgent } from "@ag-ui/client";

   const runtime = new CopilotRuntime({
     agents: {
       my_agent: new HttpAgent({ url: "http://localhost:8000/" }),
     },
   });

   const handler = createCopilotRuntimeHandler({
     runtime,
     basePath: "/api/copilotkit",
   });

   export const GET = handler;
   export const POST = handler;
   export const PATCH = handler;
   export const DELETE = handler;
   ```

3. Замените содержимое `app/layout.tsx`, обернув приложение в провайдер `<CopilotKit>`:
   ```tsx
   "use client";

   import { CopilotKit } from "@copilotkit/react-core/v2";
   import "@copilotkit/react-core/v2/styles.css";
   import "./globals.css";

   export default function RootLayout({
     children,
   }: {
     children: React.ReactNode;
   }) {
     return (
       <html lang="ru">
         <body>
           <CopilotKit
             runtimeUrl="/api/copilotkit"
             agent="my_agent"
             useSingleEndpoint={false}
           >
             {children}
           </CopilotKit>
         </body>
       </html>
     );
   }
   ```

4. Замените содержимое `app/page.tsx`, разместив компонент `<CopilotChat />`:
   ```tsx
   "use client";

   import { CopilotChat } from "@copilotkit/react-ui";
   import "@copilotkit/react-ui/styles.css";

   export default function Home() {
     return (
       <main className="h-screen w-screen flex items-center justify-center p-4">
         <div className="w-full max-w-3xl h-full border rounded-lg overflow-hidden shadow">
           <CopilotChat
             labels={{
               title: "АвтоСнаб — ИИ-ассистент закупок (HoReCa)",
               initial:
                 "Здравствуйте! Помогу сформировать список закупок. Что добавить?",
             }}
           />
         </div>
       </main>
     );
   }
   ```

5. Добавьте в конец `app/globals.css` стили для отступов ячеек таблицы и прокрутки окна чата:
   ```css
   table th,
   table td {
     padding: 6px 14px;
     text-align: left;
   }

   main > div > div {
     height: 100%;
   }
   ```

6. Запустите фронтенд:
   ```bash
   npm run dev
   ```
После запуска чат доступен в браузере по адресу `http://localhost:3000`.




## Тестирование и качество кода
- **Запуск тестов и генерация отчёта о покрытии:**
  ```bash
  poetry run pytest --cov=src --cov-report=term-missing
  ```
  Актуальные результаты покрытия кода (97%) доступны в файле: [Отчёт о покрытии тестами](coverage.txt)


- **Запуск форматеров:**
  ```bash
  poetry run black .
  poetry run isort .
  ```

- **Запуск линтеров:**
  ```bash
  poetry run flake8 .
  poetry run mypy .
  ```

## Документация

### Структура пакета `src`

| Модуль              | Назначение                                                                                                                                                                                                                                                |
|:--------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **`src/domain/`**   | Доменная модель товара (`Product`) с валидацией цены через `Decimal` и иерархия пользовательских исключений (`ProcurementError`, `ProductNotFoundError`, `ItemNotInPurchaseListError`, `InvalidQuantityError`, `InvalidPriceError`, `UnitMismatchError`). |
| **`src/services/`** | Бизнес-логика: закрытый стартовый каталог поставщика (`Catalog`, 5 позиций HoReCa) и сервис управления списком закупок (`Purchase`) с парсингом количества и пересчётом итогов в `Decimal`.                                                               |
| **`src/agent/`**    | Контейнер зависимостей `AgentDeps`, системный промпт `SYSTEM_PROMPT`, 5 серверных `@agent.tool` (`ai_get_by_name`, `ai_show_items`, `ai_add_item`, `ai_update_item`, `ai_delete_item`) и конфигурация `product_agent`.                                    |
| **`src/api/`**      | Веб-приложение FastAPI (`main.py`) с маршрутами `GET /health` и `POST /` на базе `AGUIAdapter` и изоляцией сессий по `threadId` в оперативной памяти.                                                                                                     |

### Примеры использования
```python
from src.agent.agent import product_agent
from src.agent.deps import AgentDeps

deps = AgentDeps()
response = product_agent.run_sync(
    "Добавь 5 кг картофеля и 2 л молока",
    deps=deps,
)
print(response.output)
```

## Затраченное время
- **Основная логика и бэкенд (доменная модель, сервисы на `Decimal`, инструменты агента, системный промпт, юнит- и интеграционные тесты):** ~6 часов.
- **Доработка и отладка интеграции (подключение `AGUIAdapter` и стандартного UI CopilotKit, подготовка демо-сценариев и скринкаста):** дополнительное время сверх базового слота на освоение нового стека интеграции по документации (~3-4 часа).

## Подход к разработке и роль ИИ-инструментов
- **Архитектура и ядро приложения:** доменная модель (`Product`), иерархия исключений, сервисы каталога и списка закупок с расчётами через `Decimal`, а также ключевые юнит-тесты спроектированы и реализованы самостоятельно.
- **ИИ-ассистированная разработка (Harness Engineering):** для ускорения освоения нового стека (`Pydantic AI`, протокол `AG-UI` / `CopilotKit`) использовался ИИ-ассистент по официальной документации. Все сгенерированные модули интеграции проходили обязательное архитектурное ревью, статическую проверку типов (`mypy`), линтеры (`flake8`, `black`, `isort`) и верификацию тестами (покрытие 97%).

## Глоссарий
- **AG-UI** — открытый протокол взаимодействия между пользовательским интерфейсом (CopilotKit) и бэкендом ИИ-агента.
- **HoReCa** — сегмент индустрии гостеприимства и общественного питания (отели, рестораны, кафе).
- **LLM** — большая языковая модель (*Large Language Model*).
- **MVP** — минимально жизнеспособный продукт.

## Улучшение инженерной среды и известные ограничения

### Улучшение инженерной среды
- **Контур Harness Engineering и TDD:** поверх базового шаблона внедрены проектные регламенты (`AGENTS.md`), пофазная декомпозиция (`PLANS.md`) и журнал верификации (`harness/build-log.md`) с обязательным циклом `Red → Green → Refactor`.
- **Автоматизированный контроль качества и воспроизводимость:** настроена жёсткая проверка типов (`mypy`), стиля (`flake8`, `black`, `isort`), офлайн-тестирование агента (`TestModel` / `FunctionModel`, покрытие **97%**) и режим `package-mode = false` в `pyproject.toml` для чистой установки зависимостей одной командой `poetry install`.

### Известные ограничения
- **Отсутствие персистентного хранилища (БД):** состояние списков закупок хранится в оперативной памяти (`sessions_by_thread`) и сбрасывается при перезапуске сервера или открытии новой сессии.
- **Закрытый стартовый каталог:** ассистент работает только с 5 фиксированными позициями HoReCa без административного интерфейса для динамического добавления новых товаров.
- **Зависимость от внешнего LLM API:** для работы с Google Gemini API с территории РФ требуется активный VPN или настроенный прокси (`HTTPS_PROXY`), а также соблюдение лимитов бесплатного тарифа (RPM).
