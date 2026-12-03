# Тестовое задание QA Engineer (РЦНИ)

Решение тестового задания: проверка формы бронирования переговорной комнаты.

**Тестируемая страница:** https://rcsi-science.github.io/demo-roomly/

## Структура репозитория

```
rcni-roomly-test/
├── README.md              # Инструкция по запуску
├── REPORT.md              # Отчёт о ручной проверке (5 дефектов, чек-лист, риски)
├── conftest.py            # Фикстуры Playwright (из каркаса РЦНИ)
├── pytest.ini             # Настройки pytest (Chromium, трассировка, артефакты)
├── requirements.txt       # Зависимости проекта
├── tests/
│   ├── test_smoke.py      # Инфраструктурный smoke-тест (из каркаса РЦНИ)
│   └── test_booking.py    # Три автотеста кандидата
└── artifacts/
    └── junit.xml          # Отчёт о выполнении тестов
```

## Требования к окружению

- **ОС:** Windows 10/11
- **Python:** 3.11
- **Браузер:** Chromium (устанавливается автоматически через Playwright)
- **Docker:** не требуется

## Быстрый запуск

1. Клонируйте репозиторий и перейдите в папку проекта:
   ```bash
   git clone https://github.com/VassahGhoul/rcni-roomly-test.git
   cd rcni-roomly-test
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # Windows (Git Bash)
   # или .venv\Scripts\activate для CMD/PowerShell
   ```

3. Установите зависимости и браузер:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. Запустите тесты:
   ```bash
   pytest -v
   ```

## Результаты выполнения

| Тест | Статус |
|---|---|
| `test_booking_page_is_available` (smoke) | PASSED |
| `test_successful_booking` (позитивный) | PASSED |
| `test_invalid_booking_past_date` (негативный) | PASSED |
| `test_discovered_defect_short_duration` (BUG-01) | XFAIL |

**Итог:** 3 passed, 1 xfailed. Общее время выполнения: ~20 секунд.

## Использование ИИ

При выполнении задания использовался ИИ (Qwen 3.7) для:
- Анализа исходного кода приложения (`script.js`, `index.html`) и выявления потенциальных дефектов
- Генерации boilerplate-кода автотестов и фикстур
- Форматирования отчёта и чек-листа

Самостоятельно подготовлены:
- Ручное тестирование формы и воспроизведение дефектов
- Выбор приоритетов дефектов и обоснование их значимости
- Логика тестовых сценариев (позитивный, негативный, проверка бага)
- Инженерные выводы и допущения

## Контакты

**Кандидат:** Белов Максим 
**Дата:** 4 декабря 2026 г.