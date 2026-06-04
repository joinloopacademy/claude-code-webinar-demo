"""
API integration tests using httpx + FastAPI TestClient.
Intentionally incomplete — used for /test demo.
"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_register_user():
    response = client.post("/users/register", json={
        "username": "pallav",
        "email": "pallav@joinloop.co.in",
        "password": "testpass123"
    })
    assert response.status_code == 200
    data = response.json()
    assert "user_id" in data
    assert data["username"] == "pallav"


def test_register_duplicate_user():
    client.post("/users/register", json={
        "username": "ankita",
        "email": "ankita@joinloop.co.in",
        "password": "pass"
    })
    response = client.post("/users/register", json={
        "username": "ankita",
        "email": "ankita@joinloop.co.in",
        "password": "pass"
    })
    assert response.status_code == 400


# TODO: missing tests for:
# - create_order with negative quantity
# - create_order with price=0
# - get_discounted_price with discount > 100%
# - get_discounted_price with unknown tier
# - get_user 404
