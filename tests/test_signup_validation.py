GOOD = {
    "username": "petrov_mv",
    "age": 21,
    "email": "petrov@example.ru",
    "password": "qwerty123",
}


class TestSignupValidation:
    def test_signup_ok(self, client):
        r = client.post("/api/auth/signup", json=GOOD)
        assert r.status_code == 201
        assert r.json()["username"] == "petrov_mv"

    def test_age_limit(self, client):
        r = client.post("/api/auth/signup", json={**GOOD, "age": 18})
        assert r.status_code == 422
        data = r.json()
        assert data["detail"] == "Проверка данных не пройдена"
        assert any("age" in e["field"] for e in data["errors"])

    def test_bad_email(self, client):
        r = client.post("/api/auth/signup", json={**GOOD, "email": "bad"})
        assert r.status_code == 422

    def test_short_password(self, client):
        r = client.post("/api/auth/signup", json={**GOOD, "password": "123"})
        assert r.status_code == 422
