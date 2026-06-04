import pytest

from server.api.routes_accounts import clear_accounts


class TestAccountsAsync:
    @pytest.fixture(autouse=True)
    def reset(self):
        clear_accounts()
        yield
        clear_accounts()

    async def test_create_201(self, async_client, faker):
        name = faker.user_name()
        age = faker.random_int(min=19, max=70)
        r = await async_client.post("/api/accounts", json={"username": name, "age": age})
        assert r.status_code == 201
        assert r.json()["username"] == name

    async def test_read_200(self, async_client, faker):
        payload = {"username": faker.first_name(), "age": faker.random_int(min=20, max=50)}
        uid = (await async_client.post("/api/accounts", json=payload)).json()["id"]
        r = await async_client.get(f"/api/accounts/{uid}")
        assert r.status_code == 200
        assert r.json()["age"] == payload["age"]

    async def test_read_404(self, async_client):
        r = await async_client.get("/api/accounts/77777")
        assert r.status_code == 404

    async def test_delete_204(self, async_client, faker):
        uid = (
            await async_client.post(
                "/api/accounts",
                json={"username": faker.user_name(), "age": 25},
            )
        ).json()["id"]
        assert (await async_client.delete(f"/api/accounts/{uid}")).status_code == 204

    async def test_delete_twice_404(self, async_client, faker):
        uid = (
            await async_client.post(
                "/api/accounts",
                json={"username": faker.user_name(), "age": 33},
            )
        ).json()["id"]
        await async_client.delete(f"/api/accounts/{uid}")
        assert (await async_client.delete(f"/api/accounts/{uid}")).status_code == 404
