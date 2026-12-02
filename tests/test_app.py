import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app("sqlite://")  # in-memory database for tests
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


STUDENT = {"name": "Ali Khan", "email": "ali@example.com", "program": "BSE"}


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_student(client):
    response = client.post("/api/students", json=STUDENT)
    assert response.status_code == 201
    assert response.get_json()["name"] == "Ali Khan"


def test_add_student_requires_all_fields(client):
    response = client.post("/api/students", json={"name": "No Email"})
    assert response.status_code == 400


def test_view_all_students(client):
    client.post("/api/students", json=STUDENT)
    client.post("/api/students", json={**STUDENT, "name": "Sara Ahmed"})
    response = client.get("/api/students")
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_update_student(client):
    created = client.post("/api/students", json=STUDENT).get_json()
    response = client.put(
        "/api/students/%d" % created["id"], json={"program": "BSCS"}
    )
    assert response.status_code == 200
    assert response.get_json()["program"] == "BSCS"


def test_delete_student(client):
    created = client.post("/api/students", json=STUDENT).get_json()
    response = client.delete("/api/students/%d" % created["id"])
    assert response.status_code == 200
    assert client.get("/api/students").get_json() == []


def test_update_missing_student_returns_404(client):
    response = client.put("/api/students/999", json={"name": "X"})
    assert response.status_code == 404
