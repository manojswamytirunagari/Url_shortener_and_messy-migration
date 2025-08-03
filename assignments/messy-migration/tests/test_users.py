import sys
import os
import random
import string

# Allow Python to find main.py in the parent directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import app

def random_email(prefix="user"):
    return f"{prefix}{''.join(random.choices(string.ascii_lowercase + string.digits, k=6))}@example.com"

def test_health_check():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}

def test_create_user():
    tester = app.test_client()
    email = random_email("alice")
    response = tester.post('/users', json={
        "name": "Alice",
        "email": email,
        "password": "securepass123"
    })
    assert response.status_code == 201
    assert response.json["name"] == "Alice"
    assert response.json["email"] == email
    assert "id" in response.json

def test_get_users():
    tester = app.test_client()
    response = tester.get('/users')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_search_user():
    tester = app.test_client()
    email = random_email("bob")
    # Create user Bob first
    create_resp = tester.post('/users', json={
        "name": "Bob",
        "email": email,
        "password": "somepass456"
    })
    assert create_resp.status_code == 201

    response = tester.get('/search?name=bob')
    assert response.status_code == 200
    assert isinstance(response.json, list)
    assert any(user["name"].lower() == "bob" for user in response.json)
