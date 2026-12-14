import uuid
from dataclasses import asdict

import requests

from config import API_BASE_URL
from models.user import User


def test_registration_positive(new_user):
    payload = asdict(new_user)

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 200
    assert "token" in response.json()
    assert len(response.json()["token"]) > 0

def test_registration_invalid_email():
    payload = asdict(User(username="testgg.com",password="Aa_1234!"))
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    assert "username" in response.json()["message"]
    assert response.json()["status"] == 400
    assert response.json()["error"] == "Bad Request"

def test_registration_invalid_password(new_user):
    payload = asdict(new_user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    assert "password" in response.json()["message"]
    assert response.json()["status"] == 400
    assert response.json()["error"] == "Bad Request"

