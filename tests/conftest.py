import os
os.environ["DB_NAME"] = "test_employee_management"

from datetime import date
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Department, Employee

assert engine.url.database == "test_employee_management", "Tests must run on the test database only"


@pytest.fixture(scope="session", autouse=True)
def create_tables():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture(autouse=True)
def seed_data():
    with engine.begin() as connection:
        connection.execute(text("TRUNCATE employees, departments RESTART IDENTITY CASCADE"))

    db = SessionLocal()
    try:
        db.add_all(
            [
                Department(department_name="IT"),
                Department(department_name="HR"),
                Department(department_name="Finance"),
                Department(department_name="Legal"),
            ]
        )
        db.commit()
        db.add_all(
            [
                Employee(employee_name="Neel Joshi", email="neel.joshi@example.com", department_id=1,
                         designation="Software Engineer", salary=65000, joining_date=date(2022, 3, 15)),
                Employee(employee_name="Priya Desai", email="priya.desai@example.com", department_id=2,
                         designation="HR Manager", salary=58000, joining_date=date(2021, 7, 1)),
                Employee(employee_name="Rahul Verma", email="rahul.verma@example.com", department_id=1,
                         designation="Data Analyst", salary=72000, joining_date=date(2020, 11, 20)),
                Employee(employee_name="Sneha Kapoor", email="sneha.kapoor@example.com", department_id=3,
                         designation="Accountant", salary=54000, joining_date=date(2023, 1, 9)),
            ]
        )
        db.commit()
    finally:
        db.close()
    yield


@pytest.fixture()
def client():
    return TestClient(app)