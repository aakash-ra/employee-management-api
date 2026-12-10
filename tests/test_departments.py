from decimal import Decimal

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



def test_department_salary_summary(client):
    response = client.get("/departments/1/salary-summary")
    assert response.status_code == 200
    data = response.json()
    assert data["department_name"] == "IT"
    assert data["employee_count"] == 2
    assert Decimal(data["total_salary"]) == 137000
    assert Decimal(data["average_salary"]) == 68500
    assert Decimal(data["min_salary"]) == 65000
    assert Decimal(data["max_salary"]) == 72000


def test_department_salary_summary_empty_department(client):
    # Legal (id 4) has no employees
    data = client.get("/departments/4/salary-summary").json()
    assert data["employee_count"] == 0
    assert data["total_salary"] is None


def test_department_salary_summary_invalid_id(client):
    response = client.get("/departments/999/salary-summary")
    assert response.status_code == 404


def test_update_department(client):
    response = client.put("/departments/4", json={"department_name": "Legal Affairs"})
    assert response.status_code == 200
    assert response.json()["department_name"] == "Legal Affairs"


def test_department_statistics(client):
    response = client.get("/departments/statistics")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 4
    for item in data:
        if item["department_name"] == "IT":
            assert item["employee_count"] == 2