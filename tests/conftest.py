import pytest
from faker import Faker
from fastapi.testclient import TestClient
from httpx import ASGITransport, AsyncClient

from server.api.routes_accounts import clear_accounts
from server.main import app


@pytest.fixture
def client():
    clear_accounts()
    with TestClient(app) as c:
        yield c
    clear_accounts()


@pytest.fixture
async def async_client():
    clear_accounts()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        yield ac
    clear_accounts()


@pytest.fixture
def faker():
    return Faker()
