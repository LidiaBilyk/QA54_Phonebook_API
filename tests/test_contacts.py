import requests

from config import API_BASE_URL


def test_get_contacts_without_token():
    response = requests.get(f"{API_BASE_URL}/v1/contacts")
    assert response.status_code == 403

def test_get_contacts_with_valid_token(auth_headers):
    response = requests.get(f"{API_BASE_URL}/v1/contacts", headers=auth_headers)
    assert response.status_code == 200
    body = response.json()
    assert "contacts" in body
    assert isinstance(body["contacts"], list)


# def test_get_contacts_with_invalid_token(auth_token):
#     auth_token_invalid = f"{auth_token}qwer"
#     response = requests.get(f"{API_BASE_URL}/v1/contacts", {"Authorization": f"Bearer {auth_token_invalid}"})
#     assert response.status_code == 401

def test_add_contact(auth_headers):
    new_contact= {
        "name": "John",
        "lastName": "Doe",
        "email": "test@gg.com",
        "phone": "053123456789",
        "address": "123, street",
        "description": "QA"
    }
    response = requests.post(f"{API_BASE_URL}/v1/contacts", headers=auth_headers, json=new_contact)
    assert response.status_code == 200
    assert "Contact" in response.json()["message"]

    # list_of_contacts = requests.get(f"{API_BASE_URL}/v1/contacts", headers=auth_headers).json()["contacts"]
    # new_contact['id'] = response.json()['message'][23:]
    #
    #
    # assert new_contact in list_of_contacts
    #
    # def test_add_contact(auth_headers):
    #     new_contact = {
    #         "name": "Kristina",
    #         "lastName": "Tomash",
    #         "email": "test123432@gm.com",
    #         "phone": "0557736277",
    #         "address": "Haifa",
    #         "description": "QA"
    #     }
    #
    #     response = requests.post(
    #         f"{API_BASE_URI}/v1/contacts",
    #         json=new_contact,
    #         headers=auth_headers
    #     )
    #
    #     assert response.status_code == 200
    #
    #     body = response.json()
    #     assert 'message' in body
    #     assert 'Contact was added!' in body['message']
    #
    #     new_contact['id'] = body['message'][23:]
    #     response = requests.get(f"{API_BASE_URI}/v1/contacts", headers=auth_headers)
    #     contacts = response.json()['contacts']
    #
    #     assert new_contact in contacts


