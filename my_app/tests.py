# Install pytest: pip install pytest
# This is a simple test file to demonstrate the CI pipeline
import pytest
from fastapi.testclient import TestClient
from my_app.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_todo():
    response = client.post(
        "/todos/",
        json={"title": "Test Task", "description": "This is a test"},
    )
    assert response.status_code == 201
    assert response.json()["item"]["title"] == "Test Task"