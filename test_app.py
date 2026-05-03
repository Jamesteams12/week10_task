import pytest
from app import app, TASKS

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        TASKS.clear()
        yield c

def test_index_loads(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"SA Todo" in r.data

def test_add_task(client):
    r = client.post("/add", data={"text": "Buy milk"}, follow_redirects=True)
    assert r.status_code == 200
    assert b"Buy milk" in r.data
    assert len(TASKS) == 1

def test_add_empty_rejected(client):
    r = client.post("/add", data={"text": ""}, follow_redirects=True)
    assert len(TASKS) == 0

def test_toggle_task(client):
    client.post("/add", data={"text": "Test"})
    task_id = TASKS[0]["id"]
    client.post(f"/toggle/{task_id}", follow_redirects=True)
    assert TASKS[0]["done"] is True

def test_delete_task(client):
    client.post("/add", data={"text": "Test"})
    task_id = TASKS[0]["id"]
    r = client.post(f"/delete/{task_id}", follow_redirects=True)
    assert r.status_code == 200
    assert len(TASKS) == 0