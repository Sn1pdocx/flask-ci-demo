import pytest
from app import create_app


@pytest.fixture
def client():
    # Створення застосунку в режимі тестування
    app = create_app({"TESTING": True})

    # Створення тестового клієнта
    with app.test_client() as client:
        yield client