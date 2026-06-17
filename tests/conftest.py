"""
Фикстуры для тестов API регистрации.
Содержит фикстуры для сессии, базового URL и генерации тестовых данных.
"""

import pytest
import requests
from faker import Faker


@pytest.fixture(scope="session")
def api_session():
    """
    Фикстура для создания и закрытия HTTP-сессии.
    """
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture(scope="session")
def base_url():
    """
    Фикстура для базового URL тестируемого API.
    """
    return "https://automation.tivaliclub.com/fcle"


@pytest.fixture(scope="session")
def fake():
    """Фикстура для генерации случайных данных"""
    f = Faker()
    f.unique.clear()
    return f
