from sqlalchemy import text
from app.database import engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

def test_database_connection():
    with engine.connect() as connection:
        assert connection.execute(text("SELECT 1")).scalar() == 1



NEW_EMPLOYEE = {
    "employee_name": "Amit Shah",
    "email": "amit.shah@example.com",
    "department_id": 1,
    "designation": "Developer",
    "salary": 60000,
    "joining_date": "2024-02-01",
}


def test_create_employee(client):
    response = client.post("/employees", json=NEW_EMPLOYEE)
    assert response.status_code == 201
    assert response.json()["email"] == "amit.shah@example.com"


def test_get_employee(client):
    response = client.get("/employees/1")
    assert response.status_code == 200
    assert response.json()["employee_name"] == "Neel Joshi"


def test_update_employee(client):
    response = client.put("/employees/1", json={**NEW_EMPLOYEE, "salary": 70000})
    assert response.status_code == 200
    assert response.json()["salary"] == 70000


def test_delete_employee(client):
    response = client.delete("/employees/1")
    assert response.status_code == 204
    assert client.get("/employees/1").status_code == 404


def test_create_employee_duplicate_email(client):
    response = client.post("/employees", json={**NEW_EMPLOYEE, "email": "neel.joshi@example.com"})
    assert response.status_code == 409


def test_get_invalid_employee_id(client):
    response = client.get("/employees/999")
    assert response.status_code == 404


def test_create_employee_invalid_department(client):
    response = client.post("/employees", json={**NEW_EMPLOYEE, "department_id": 999})
    assert response.status_code == 400





def test_create_employee_missing_fields(client):
    response = client.post("/employees", json={"employee_name": "Amit Shah"})
    assert response.status_code == 422


def test_create_employee_negative_salary(client):
    response = client.post("/employees", json={**NEW_EMPLOYEE, "salary": -100})
    assert response.status_code == 422


def test_filter_employees_by_department(client):
    response = client.get("/employees", params={"department_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(emp["department_id"] == 1 for emp in data)


def test_employees_pagination(client):
    response = client.get("/employees", params={"skip": 1, "limit": 2})
    assert response.status_code == 200
    assert len(response.json()) == 2

    assert client.get("/employees", params={"skip": -1}).status_code == 422


def test_employee_statistics(client):
    response = client.get("/employees/statistics")
    assert response.status_code == 200
    data = response.json()
    assert data["total_employees"] == 4
    assert data["average_salary"] == 62250
    assert data["min_salary"] == 54000
    assert data["max_salary"] == 72000





def test_database_error_handling(client, monkeypatch):
    def broken_commit(self):
        raise OperationalError("simulated failure", None, Exception("database is down"))
    monkeypatch.setattr(Session, "commit", broken_commit)
    response = client.post("/employees", json=NEW_EMPLOYEE)
    assert response.status_code == 503
    assert "Database connection failed" in response.json()["detail"]
    monkeypatch.undo()
    assert len(client.get("/employees").json()) == 4