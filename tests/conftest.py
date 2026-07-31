import pytest
from fastapi.testclient import TestClient

from src.main import app, get_store
from src.storage import ExpenseStore


@pytest.fixture
def client():
    fresh_store = ExpenseStore()
    app.dependency_overrides[get_store] = lambda: fresh_store
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
