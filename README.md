# Автоматизация тестирования API: {JSON} Placeholder

Данный проект представляет собой тестовый фреймворк для автоматизации тестирования REST API сервиса JSONPlaceholder (https://jsonplaceholder.typicode.com). Построен
на стеке Python + Pytest + Requests

## Технологии и версии

| Инструмент        | Версия  | Назначение                                 |
|:------------------|:--------|:-------------------------------------------|
| **Python**        | `3.10+` | Язык программирования                      |
| **Pytest**        | `7.4+`  | Фреймворк для организации и запуска тестов |
| **Requests**      | `2.31+` | HTTP-клиент для отправки запросов к API    |
| **Allure-pytest** | `2.13+` | Генерация детальных отчетов с вложениями   |

---

## Запуск проекта

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/AGaniushkina/ApiTests.git
   cd ApiTests
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # macOS/Linux:
    source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
    pip install -r requirements.txt
   ```

## Запуск тестов

* **Запуск всех тестов:**
    ```bash
    pytest
    ```

## Отчетность (Allure)

Результаты сохраняются в папку `allure-results`.

```bash
allure serve allure-results
```
