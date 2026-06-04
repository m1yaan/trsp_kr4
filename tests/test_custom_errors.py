class TestCustomErrors:
    def test_verify_ok(self, client):
        r = client.get("/api/demo/verify/7")
        assert r.status_code == 200
        assert r.json()["amount"] == 7

    def test_exception_a(self, client):
        r = client.get("/api/demo/verify/-2")
        assert r.status_code == 400
        body = r.json()
        assert body["error_type"] == "CustomExceptionA"
        assert "отрицательным" in body["detail"]

    def test_catalog_ok(self, client):
        r = client.get("/api/demo/catalog/10")
        assert r.status_code == 200
        assert r.json()["title"] == "Клавиатура"

    def test_exception_b(self, client):
        r = client.get("/api/demo/catalog/404")
        assert r.status_code == 404
        body = r.json()
        assert body["error_type"] == "CustomExceptionB"
