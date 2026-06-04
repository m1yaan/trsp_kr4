class TestAccountsSync:
    def test_create(self, client):
        r = client.post("/api/accounts", json={"username": "anna", "age": 24})
        assert r.status_code == 201
        assert r.json()["id"] == 1

    def test_read(self, client):
        uid = client.post("/api/accounts", json={"username": "ivan", "age": 30}).json()["id"]
        r = client.get(f"/api/accounts/{uid}")
        assert r.status_code == 200
        assert r.json()["username"] == "ivan"

    def test_read_missing(self, client):
        assert client.get("/api/accounts/5000").status_code == 404

    def test_delete(self, client):
        uid = client.post("/api/accounts", json={"username": "olga", "age": 19}).json()["id"]
        assert client.delete(f"/api/accounts/{uid}").status_code == 204
        assert client.get(f"/api/accounts/{uid}").status_code == 404

    def test_delete_missing(self, client):
        assert client.delete("/api/accounts/5000").status_code == 404
