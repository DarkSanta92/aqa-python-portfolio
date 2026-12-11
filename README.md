# AQA Python Portfolio Framework (API + UI + CI/CD)

Тестовый фреймворк на Python для автоматизации API и UI тестирования, построенный с использованием **Pytest**, **Requests**, **Pydantic**, **Playwright (Page Object Model)**, **Allure Report** и **GitHub Actions**.

## Стек технологий
- **Язык и раннер:** Python 3.11+, Pytest
- **API-тестирование:** `requests` + валидация контрактов и схем через `Pydantic` (стенд [DummyJSON](https://dummyjson.com))
- **UI-тестирование:** `Playwright` (синхронный API) + паттерн `Page Object Model` (стенд [SauceDemo](https://saucedemo.com))
- **Отчётность:** `Allure Report` (`@allure.step` + автоматический скриншот экрана при падении UI-теста)
- **CI/CD:** `GitHub Actions` (автоматический прогон тестов при каждом push / pull request с сохранением артефактов Allure)

## Структура проекта
```text
├── .github/workflows/
│   └── tests.yml           # CI/CD пайплайн GitHub Actions
├── models/
│   └── api_models.py       # Pydantic-модели для валидации JSON-схем API
├── pages/
│   ├── base_page.py        # Базовый класс Page Object с общими методами
│   ├── login_page.py       # Page Object страницы авторизации SauceDemo
│   └── inventory_page.py   # Page Object каталога товаров SauceDemo
├── tests/
│   ├── api/
│   │   ├── conftest.py     # Фикстуры HTTP-сессии и JWT-авторизации (scope="session")
│   │   ├── test_auth.py    # Тесты авторизации (200, 400, Bearer-токен)
│   │   └── test_products.py# Тесты каталога товаров (валидация схемы, 404)
│   ├── ui/
│   │   └── test_saucedemo.py # E2E UI-сценарии (логин, locked_out_user, корзина)
│   └── conftest.py         # Настройки viewport браузера и хук скриншота при падении
├── pytest.ini              # Конфигурация Pytest и директория Allure
└── requirements.txt        # Зафиксированные зависимости проекта
```

## Локальный запуск

1. Клонировать репозиторий и перейти в директорию проекта:
```bash
git clone <URL_РЕПОЗИТОРИЯ>
cd aqa-python-portfolio
```

2. Создать и активировать виртуальное окружение:
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate
```

3. Установить зависимости и браузер Chromium:
```bash
pip install -r requirements.txt
playwright install chromium
```

4. Запустить все тесты:
```bash
pytest
```

5. Запустить UI-тесты в визуальном режиме (с открытием браузера):
```bash
pytest tests/ui --headed
```
