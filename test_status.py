import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_status():
    response = client.get('/status')
    assert response.status_code == 200
    data = response.json()
    assert data['name'] == 'My FastAPI'
    assert data['version'] == '0.1.0'