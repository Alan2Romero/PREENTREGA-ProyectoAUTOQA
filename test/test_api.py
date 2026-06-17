import requests
import pytest_check as check
import pytest 

headers = {
    "x-api-key" : "free_user_3EKK8lwf7dFhsZLDEZRcKMoEwVi"
}

URL = "https://reqres.in/api/users?page=2"

@pytest.mark.API
def test_get_allusers():
    r = requests.get(URL)
    check.equal(r.status_code,200)
    data = r.json()
    check.equal(data['page'], 2)
    check.greater(data['data'], 0)

@pytest.mark.API
def test_create_user():
    body = {
        "name":"Jose",
        "email": "eve.holt@reqrest.in",
        "password": "cityslicka"
    }

    response = requests.post("https://reqres.in/api/login", headers=headers, json=body)

    data = response.json()

    check.equal(response.status_code, 201)
    check.equal(response.status_code, 200)
    check.equal(data["name"], body["name"])
    check.equal(data["email"], body["email"])
    check.equal(data["password"], body["password"])

@pytest.mark.API
def test_delete_user():
    user_id = 2
    response = requests.get(f"{URL}/{user_id}", headers=headers)
    check.equal(response.status_code, 204)
    check.equal(response.text, "")

@pytest.mark.API
def test_get_specificuser():
    user_id = 2
    response = requests.get(f"{URL}/{user_id}", headers=headers)
    check.equal(response.status_code, 200)

    data = response.json()
    check.equal(data["data"]["id"], user_id)
    check.is_not_none(data["data"]["email"])
