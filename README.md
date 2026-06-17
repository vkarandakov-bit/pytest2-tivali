# Тестовое задание: Автоматизация тестов API регистрации

##  Описание проекта

Набор автоматизированных тестов на Python с использованием библиотеки **pytest** для проверки эндпоинта создания нового аккаунта:

- **Метод:** `POST`
- **Эндпоинт:** `/api/Auth/signup`
- **Базовый URL:** `https://automation.tivaliclub.com/fcle`
- **Документация Swagger:** https://automation.tivaliclub.com/fcle/swagger/index.html


##  Установка зависимостей

### Создание виртуального окружения

```bash 
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows
```

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск тестов

```bash
# Запуск всех тестов с подробным выводом
pytest tests/ -v

# Запуск с выводом print-сообщений
pytest tests/ -v -s

# Запуск класса
pytest tests/test_signup.py::TestAuthSignup -v

# Запуск с отдельного метода в классе(на примере первого)
pytest tests/test_signup.py::TestAuthSignup::test_new_account_created -v

```

## Структура проекта

``````text
pytest2-tivali/
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_signup.py
├── .gitignore
├── README.md
└── requirements.txt
``````

## Назначение файлов

| Файл | Назначение                                                                           |
|---|--------------------------------------------------------------------------------------|
| `tests/test_signup.py` | Тесты для эндпоинта `POST /api/Auth/signup`                                          |
| `tests/conftest.py` | Общие фикстуры pytest: `api_session`, `base_url`, `fake`                             |
| `tests/__init__.py` | Инициализация пакета тестов                    |
| `requirements.txt` | Зависимости проекта                                                                  |
| `README.md` | Описание проекта, инструкции по запуску, структура, назначение файлов, пример вывода |
| `.gitignore` | Исключения для Git                   |


## Пример вывода тестов
```textmate
====================================================================== 5 passed in 1.37s =======================================================================
(.venv) PS C:\PythonProjects\pytest2-tivali> pytest tests/ -v -s
===================================================================== test session starts ======================================================================
platform win32 -- Python 3.14.4, pytest-9.1.0, pluggy-1.6.0 -- C:\PythonProjects\pytest2-tivali\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\PythonProjects\pytest2-tivali
plugins: Faker-40.23.0
collected 5 items

tests/test_signup.py::TestAuthSignup::test_new_account_created PASSED
tests/test_signup.py::TestAuthSignup::test_signup_existing_email PASSED
tests/test_signup.py::TestAuthSignup::test_signup_validation_errors[empty_body] PASSED
tests/test_signup.py::TestAuthSignup::test_signup_validation_errors[invalid_format] PASSED
tests/test_signup.py::TestAuthSignup::test_signup_validation_errors[empty_string] PASSED

====================================================================== 5 passed in 1.35s ================
```

