# Закрепление Python: подборка задач LeetCode и финальный консольный проект

Этот план рассчитан на этап **после прохождения 10 базовых лабораторных работ**. Главная цель при решении задач ниже — не просто пройти тесты, а использовать идиомы стандартной библиотеки Python (`collections`, `itertools`, `heapq`, comprehensions, распаковку), избегая императивного стиля C#.

## Часть 1. Подборка задач на LeetCode по ключевым темам Python

### 1. Хеш-таблицы, `Counter`, `defaultdict` и `set`

*Задачи на закрепление работы со словарями, множествами и модулем `collections`.*

| № | Название задачи | Уровень | На чём сфокусироваться в Python |
| :--- | :--- | :--- | :--- |
| **1** | **Two Sum** | Easy | Однопроходный поиск через `dict` и `enumerate(nums)`. |
| **217** | **Contains Duplicate** | Easy | Сравнение `len(nums) != len(set(nums))` в одну строку. |
| **242** | **Valid Anagram** | Easy | Использование `collections.Counter(s) == Counter(t)`. |
| **49** | **Group Anagrams** | Medium | Группировка через `collections.defaultdict(list)` с ключом `tuple(sorted(word))` (почему кортеж, а не список). |
| **347** | **Top K Frequent Elements** | Medium | `Counter(nums).most_common(k)` или bucket sort через списковые включения. |
| **128** | **Longest Consecutive Sequence** | Medium | Поиск начала последовательности в `set` за $O(n)$ без сортировки. |
| **560** | **Subarray Sum Equals K** | Medium | Префиксные суммы + `defaultdict(int)`. |

### 2. Строки, срезы (Slicing) и два указателя

*Задачи на закрепление неизменяемости строк, `.join()`, срезов и генераторных выражений.*

| № | Название задачи | Уровень | На чём сфокусироваться в Python |
| :--- | :--- | :--- | :--- |
| **125** | **Valid Palindrome** | Easy | Очистка строки через генератор `"".join(ch.lower() for ch in s if ch.isalnum())` и сравнение со срезом `clean[::-1]`. |
| **151** | **Reverse Words in a String** | Medium | Идиоматичное решение в одну строку: `" ".join(s.split()[::-1])`. |
| **3** | **Longest Substring Without Repeating Characters** | Medium | Скользящее окно (Sliding Window) с использованием `dict` или `set`. |
| **438** | **Find All Anagrams in a String** | Medium | Фиксированное окно и сравнение объектов `Counter`. |
| **76** | **Minimum Window Substring** | Hard | Продвинутое скользящее окно с подсчётом дефицита символов через `Counter`. |

### 3. Стеки, очереди (`deque`) и приоритетные очереди (`heapq`)

*В Python нет отдельного класса `Stack` (используется `list`), а для очередей используется двусторонняя очередь `collections.deque` и модуль кучи `heapq`.*

| № | Название задачи | Уровень | На чём сфокусироваться в Python |
| :--- | :--- | :--- | :--- |
| **20** | **Valid Parentheses** | Easy | Использование `list` как стека (`append` / `pop`) и словаря соответствия скобок. |
| **739** | **Daily Temperatures** | Medium | Монотонный стек с хранением индексов и `enumerate`. |
| **933** | **Number of Recent Calls** | Easy | Использование `collections.deque` и метода `popleft()` за $O(1)$. |
| **215** | **Kth Largest Element in an Array** | Medium | Модуль `heapq` (`heapq.nlargest` или поддержание min-heap размера $k$). |
| **355** | **Design Twitter** | Medium | Проектирование класса с `defaultdict(set)`, `deque(maxlen=10)` и `heapq.merge`. |
| **295** | **Find Median from Data Stream** | Hard | Две кучи (`min-heap` и `max-heap` через инверсию знака `-num`). |

### 4. Интервалы, сортировка с `key=lambda` и `itertools`

*Задачи на закрепление функции `sorted()`, пользовательских ключей сортировки и распаковки.*

| № | Название задачи | Уровень | На чём сфокусироваться в Python |
| :--- | :--- | :--- | :--- |
| **56** | **Merge Intervals** | Medium | Сортировка `intervals.sort(key=lambda x: x[0])` и обновление последнего элемента `merged[-1][1]`. |
| **253** | **Meeting Rooms II** *(или **435. Non-overlapping Intervals**)* | Medium | Сортировка интервалов + `heapq` для отслеживания ближайшего освобождения комнаты. |
| **238** | **Product of Array Except Self** | Medium | Работа со срезами и проходами в прямом и обратном направлении (`range(len(nums) - 1, -1, -1)`). |
| **17** | **Letter Combinations of a Phone Number** | Medium | Сравнение рекурсивного backtracking с готовым декартовым произведением `itertools.product`. |

### 5. Проектирование структур данных и ООП в Python

*Задачи на закрепление магических методов, инкапсуляции и работы со ссылками.*

| № | Название задачи | Уровень | На чём сфокусироваться в Python |
| :--- | :--- | :--- | :--- |
| **146** | **LRU Cache** | Medium | Реализация через `collections.OrderedDict` (`move_to_end`, `popitem(last=False)`) и сравнение с ручной реализацией на двусвязном списке. |
| **380** | **Insert Delete GetRandom O(1)** | Medium | Связка `list` + `dict` (хранение индекса элемента в словаре) + `random.choice()`. |
| **208** | **Implement Trie (Prefix Tree)** | Medium | Дерево префиксов на вложенных словарях или `@dataclass`. |
| **981** | **Time Based Key-Value Store** | Medium | `defaultdict(list)` + бинарный поиск через стандартный модуль `bisect.bisect_right`. |

---

## Часть 2. Финальный консольный проект: «DevPulse — CLI-монитор сервисов и анализатор логов»

### 1. Зачем нужен этот проект и какую задачу он решает

Представь, что ты сопровождаешь микросервисный бэкенд (например, написанный на C# / ASP.NET Core или Python) и у тебя нет громоздких систем вроде Prometheus + Grafana + ELK, но нужно быстро диагностировать сбои прямо из терминала сервера:

1. **Проблема №1 (Мониторинг доступности):** У тебя есть 10–20 внутренних и внешних HTTP-эндпоинтов (API авторизации, платёжный шлюз, база, сторонние вебхуки). Если проверять их последовательно в цикле, опрос займёт 20–30 секунд. Нужен инструмент, который **асинхронно (параллельно)** опросит все адреса за 1–2 секунды, замерит время ответа (latency), проверит HTTP-статусы и запишет историю в локальную БД SQLite, чтобы потом можно было посчитать SLA / аптайм за сутки.
2. **Проблема №2 (Поиск деградации в больших логах):** На продакшене упал сервис, и у тебя есть файл `app.log` размером 2 ГБ. Открыть его в блокноте невозможно, а просто `grep ERROR` выдаст 50 000 строк за неделю и не покажет, когда именно случился лавинообразный сбой. Нужен **потоковый анализатор**, который читает файл построчно с нулевым расходом лишней памяти и с помощью алгоритма скользящего окна находит точные временные интервалы, когда плотность ошибок превысила норму (например, «более 5 ошибок за 60 секунд»).

**DevPulse** решает обе эти задачи в виде единой консольной утилиты с тремя подкомандами (`check`, `stats`, `analyze-logs`).

### 2. Сценарии использования и примеры данных (Вход → Выход)

#### Сценарий А: Проверка доступности сервисов (`check`)

**Входные данные — файл `config.json`:**
Пользователь описывает список сервисов, ожидаемый HTTP-код ответа, таймаут и лимит одновременных запросов:

```json
{
  "max_concurrency": 5,
  "endpoints": [
    {
      "name": "Auth Service",
      "url": "https://httpbin.org/status/200",
      "timeout_sec": 2.0,
      "expected_status": 200
    },
    {
      "name": "Payment Gateway",
      "url": "https://httpbin.org/delay/3",
      "timeout_sec": 1.5,
      "expected_status": 200
    },
    {
      "name": "Billing Webhook",
      "url": "https://httpbin.org/status/503",
      "timeout_sec": 2.0,
      "expected_status": 200
    }
  ]
}
```

**Запуск в терминале:**
```bash
python -m devpulse check --config config.json
```

**Ожидаемый вывод в терминале:**
Программа запускает проверки конкурентно, сохраняет результаты в `devpulse.db` (SQLite) и печатает сводную таблицу:

```text
[2026-12-14 08:15:00] Running healthchecks for 3 endpoints (concurrency=5)...

Service           | Status | HTTP | Latency   | Details
------------------+--------+------+-----------+-----------------------------
Auth Service      | UP     | 200  | 184.2 ms  | OK
Payment Gateway   | DOWN   | -    | 1502.1 ms | TimeoutError (> 1.5s)
Billing Webhook   | DOWN   | 503  | 210.5 ms  | Expected 200, got 503

Summary: 1 UP, 2 DOWN | Total execution time: 1.51s (saved to devpulse.db)
```
*(Дополнительно можно реализовать флаг `--watch 10`, который повторяет эту проверку каждые 10 секунд в реальном времени до нажатия `Ctrl+C`.)*

---

#### Сценарий Б: Статистика аптайма из истории (`stats`)

**Входные данные:**
Записи, накопленные в SQLite-базе `devpulse.db` за предыдущие запуски команды `check`.

**Запуск в терминале:**
```bash
python -m devpulse stats --hours 24
```

**Ожидаемый вывод в терминале:**
Агрегация по каждому сервису за последние 24 часа:

```text
Service           | Checks | Uptime (%) | Avg Latency | P95 Latency | Last Status
------------------+--------+------------+-------------+-------------+------------
Auth Service      | 120    | 100.0%     | 175.4 ms    | 240.0 ms    | UP
Payment Gateway   | 120    | 92.5%      | 410.2 ms    | 1500.0 ms   | DOWN
Billing Webhook   | 120    | 98.3%      | 198.7 ms    | 310.5 ms    | DOWN
```

---

#### Сценарий В: Потоковый поиск всплесков ошибок в логах (`analyze-logs`)

**Входные данные — текстовый файл `app.log`:**
Стандартный лог приложения, где вперемешку идут информационные сообщения, предупреждения и ошибки:

```text
2026-12-14 08:00:01 [INFO] auth: User id=42 logged in
2026-12-14 08:01:10 [WARN] billing: Slow query took 450ms
2026-12-14 08:05:12 [ERROR] db: Connection pool exhausted
2026-12-14 08:05:19 [ERROR] auth: Failed to validate token: DB timeout
2026-12-14 08:05:25 [ERROR] billing: Transaction rollback for order=991
2026-12-14 08:05:40 [ERROR] db: Connection refused on port 5432
2026-12-14 08:09:00 [INFO] db: Connection restored
2026-12-14 08:15:03 [ERROR] gateway: Upstream 502 Bad Gateway
```

**Запуск в терминале:**
Просим утилиту найти все 60-секундные окна, в которых произошло **3 или более** ошибок (`ERROR`), и сохранить детальный отчёт в JSON:
```bash
python -m devpulse analyze-logs --file app.log --window 60 --threshold 3 --out anomalies.json
```

**Ожидаемый вывод в терминале:**
```text
Analyzing 'app.log' (window=60s, threshold>=3 errors)...

Processed lines : 8
Total ERRORs    : 5
Anomalies found : 1

[ANOMALY #1] 2026-12-14 08:05:12 -> 2026-12-14 08:05:40 (4 errors in 28s)
  Top failing components: db (2), auth (1), billing (1)
  Sample message: "Connection pool exhausted"

Report saved to anomalies.json
```

**Содержимое сгенерированного `anomalies.json`:**
```json
{
  "file": "app.log",
  "window_sec": 60,
  "threshold": 3,
  "total_lines": 8,
  "total_errors": 5,
  "anomalies": [
    {
      "start_time": "2026-12-14T08:05:12",
      "end_time": "2026-12-14T08:05:40",
      "error_count": 4,
      "by_component": {
        "db": 2,
        "auth": 1,
        "billing": 1
      },
      "messages": [
        "db: Connection pool exhausted",
        "auth: Failed to validate token: DB timeout",
        "billing: Transaction rollback for order=991",
        "db: Connection refused on port 5432"
      ]
    }
  ]
}
```

### 3. Архитектура проекта

Организуй проект в виде модульного Python-пакета (по аналогии с разделением на слои в .NET-решениях):

```text
devpulse/
├── devpulse/
│   ├── __init__.py
│   ├── __main__.py         # Точка входа для запуска через `python -m devpulse`
│   ├── cli.py              # Разбор аргументов командной строки (argparse)
│   ├── models.py           # Модели данных (@dataclass): EndpointConfig, CheckResult, LogEntry, LogAnomaly
│   ├── checker.py          # Асинхронный HTTP-чекер (asyncio + aiohttp или httpx)
│   ├── log_analyzer.py     # Потоковый парсер логов на генераторах (yield) и deque
│   ├── storage.py          # Работа с SQLite (модуль sqlite3, создание таблиц, выборка статистики)
│   └── reporter.py         # Форматирование таблиц для терминала и экспорт в JSON
├── tests/
│   ├── test_log_analyzer.py
│   ├── test_checker.py
│   └── test_storage.py
├── config.json             # Пример конфигурации URL
└── pyproject.toml          # Зависимости (aiohttp/httpx, pytest, mypy, ruff)
```

### 4. Пошаговый план разработки

#### Этап 1. Модели и валидация конфига (`models.py`)
* Опиши модели `EndpointConfig` и `CheckResult` с помощью `@dataclass(frozen=True)`.
* Реализуй функцию `load_config(path: Path) -> AppConfig`. Проверь, что `timeout_sec > 0`, `url` начинается с `http://` или `https://`, а список `endpoints` не пуст. При ошибке выбрасывай собственное исключение `ConfigError`.

#### Этап 2. Асинхронный HTTP-чекер (`checker.py`)
* Напиши корутину `check_endpoint(session, endpoint: EndpointConfig, sem: asyncio.Semaphore) -> CheckResult`.
* Используй `async with sem:` для ограничения числа одновременных запросов.
* Замеряй время ответа через `start = time.perf_counter()` до запроса и `(time.perf_counter() - start) * 1000` в блоке `finally`.
* Перехватывай `asyncio.TimeoutError` и сетевые исключения клиента (`aiohttp.ClientError` / `httpx.RequestError`), превращая их в `CheckResult(is_up=False, error=...)`, чтобы сбой одного сервиса не ронял весь `asyncio.gather`.

#### Этап 3. Хранилище SQLite (`storage.py`)
* Реализуй класс `MetricsStorage` с методами `init_db()`, `save_results(results: list[CheckResult])` и `get_stats(hours: int)`.
* Используй стандартный модуль `sqlite3` и контекстный менеджер `with sqlite3.connect(self.db_path) as conn:` для автоматического коммита или отката транзакции.

#### Этап 4. Потоковый анализатор логов (`log_analyzer.py`)
* **Главное ограничение:** Запрещено загружать файл целиком в список (`file.readlines()`). Используй построчную итерацию `for line in file:` и функции-генераторы (`yield`).
* Скомпилируй регулярное выражение `LOG_PATTERN = re.compile(r"^(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(?P<level>\w+)\] (?P<component>[\w-]+): (?P<msg>.*)$")`.
* Для поиска всплесков ошибок поддерживай `window = collections.deque()` с объектами `LogEntry`: при поступлении новой ошибки удаляй слева (`window.popleft()`) все записи, которые старше текущей более чем на `window_sec` секунд. Если `len(window) >= threshold`, формируй событие `LogAnomaly`.

#### Этап 5. CLI и тестирование (`cli.py`, `reporter.py`, `tests/`)
* Собери единую точку входа в `cli.py` с помощью `argparse.ArgumentParser` и `add_subparsers()` для команд `check`, `stats` и `analyze-logs`.
* Напиши модульные тесты:
  * Протестируй `log_analyzer.py`, передавая вместо файла объект `io.StringIO` с тестовыми строками логов.
  * Протестируй `storage.py` на базе в оперативной памяти (`sqlite3.connect(":memory:")`).
  * Протестируй `checker.py` с подменой HTTP-ответов через `unittest.mock.AsyncMock`.