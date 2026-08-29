import pytest
from fastapi.testclient import TestClient

from app.routers import users
from main import app


@pytest.fixture(autouse=True)
def clear_users():
    users.users.clear()


client = TestClient(app)

VALID_USER = {"name": "Matheus", "email": "matheus@example.com", "password": "senha123"}


class TestRegister:
    def test_creates_user_successfully(self):
        response = client.post("/api/users", json=VALID_USER)

        assert response.status_code == 201
        assert response.json() == {"name": "Matheus", "email": "matheus@example.com"}
        assert "password" not in response.json()

    def test_normalizes_email_to_lowercase(self):
        response = client.post("/api/users", json={**VALID_USER, "email": "MATHEUS@EXAMPLE.COM"})

        assert response.status_code == 201
        assert response.json()["email"] == "matheus@example.com"

    def test_rejects_duplicate_email(self):
        client.post("/api/users", json=VALID_USER)

        response = client.post("/api/users", json=VALID_USER)

        assert response.status_code == 409
        assert response.json()["detail"] == "E-mail já cadastrado."

    def test_duplicate_email_case_insensitive(self):
        client.post("/api/users", json=VALID_USER)

        response = client.post("/api/users", json={**VALID_USER, "email": "Matheus@EXAMPLE.com"})

        assert response.status_code == 409

    def test_rejects_invalid_email(self):
        response = client.post("/api/users", json={**VALID_USER, "email": "invalido"})

        assert response.status_code == 422

    def test_rejects_short_password(self):
        response = client.post("/api/users", json={**VALID_USER, "password": "12345"})

        assert response.status_code == 422

    def test_rejects_short_name(self):
        response = client.post("/api/users", json={**VALID_USER, "name": "X"})

        assert response.status_code == 422


class TestLogin:
    def register(self):
        client.post("/api/users", json=VALID_USER)

    def test_logs_in_with_correct_credentials(self):
        self.register()

        response = client.post(
            "/api/login",
            json={"email": "matheus@example.com", "password": "senha123"},
        )

        assert response.status_code == 200
        assert response.json() == {"name": "Matheus", "email": "matheus@example.com"}

    def test_login_is_case_insensitive_for_email(self):
        self.register()

        response = client.post(
            "/api/login",
            json={"email": "MATHEUS@example.com", "password": "senha123"},
        )

        assert response.status_code == 200

    def test_rejects_login_with_wrong_password(self):
        self.register()

        response = client.post(
            "/api/login",
            json={"email": "matheus@example.com", "password": "errada"},
        )

        assert response.status_code == 401
        assert response.json()["detail"] == "E-mail ou senha incorretos."

    def test_rejects_login_for_unregistered_email(self):
        response = client.post(
            "/api/login",
            json={"email": "ninguem@example.com", "password": "senha123"},
        )

        assert response.status_code == 401

    def test_rejects_login_with_missing_fields(self):
        response = client.post("/api/login", json={"email": "matheus@example.com"})

        assert response.status_code == 422
