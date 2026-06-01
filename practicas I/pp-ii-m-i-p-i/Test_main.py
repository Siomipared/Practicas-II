from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()


def test_list_questions():
    r = client.get("/questions")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_list_questions_pagination():
    r = client.get("/questions?skip=0&limit=5")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) <= 5


def test_get_question_not_found():
    r = client.get("/questions/999999")
    assert r.status_code == 200
    assert "error" in r.json()


def test_stats():
    r = client.get("/stats")
    assert r.status_code == 200
    data = r.json()
    assert "total" in data
    assert "by_category" in data
    assert isinstance(data["by_category"], list)


def test_create_question():
    payload = {
        "question": "Cual es la capital de Argentina?",
        "answer": "Buenos Aires",
        "category": "geography"
    }
    r = client.post("/questions", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["question"] == payload["question"]
    assert data["answer"] == payload["answer"]
    assert "id" in data


def test_create_question_missing_fields():
    payload = {"question": "Pregunta sin respuesta"}
    r = client.post("/questions", json=payload)
    assert r.status_code == 422


def test_list_by_category_not_found():
    r = client.get("/questions/category/categoria_que_no_existe_xyz")
    assert r.status_code == 200
    assert "error" in r.json()