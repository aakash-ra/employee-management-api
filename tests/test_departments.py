def test_create_department(client):
    response = client.post("/departments", json={"department_name": "Marketing"})
    assert response.status_code == 201
    assert response.json()["department_name"] == "Marketing"


def test_create_duplicate_department(client):
    # "IT" already exists in the seed data
    response = client.post("/departments", json={"department_name": "IT"})
    assert response.status_code == 409


def test_delete_empty_department(client):
    # Legal (id 4) has no employees, so deleting it is allowed
    response = client.delete("/departments/4")
    assert response.status_code == 204
    assert client.get("/departments/4").status_code == 404


def test_delete_department_with_employees_is_blocked(client):
    # IT (id 1) has 2 employees, so deletion must be refused
    response = client.delete("/departments/1")
    assert response.status_code == 409


def test_get_invalid_department_id(client):
    response = client.get("/departments/999")
    assert response.status_code == 404