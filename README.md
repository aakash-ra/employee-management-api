# Employee Management API (FastAPI + PostgreSQL)
REST API to manage employees and departments. Data is stored in PostgreSQL and accessed through SQLAlchemy.

## Tech stack
Python 3.12, FastAPI, Uvicorn, PostgreSQL, SQLAlchemy 2, Psycopg 3, Pydantic v2, python-dotenv, Pytest.

## Setup

1. Install PostgreSQL and pgAdmin. In pgAdmin create a database named `employee_management`.
2. In pgAdmin open the Query Tool on that database and run `sql/schema.sql`, then `sql/sample_data.sql`.
3. Create the virtual environment and install packages (PowerShell):

```
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

4. Configure the database connection. Copy `.env.example` to `.env` and fill in your values:

```
Copy-Item .env.example .env
```

| Variable | Meaning |
|---|---|
| DB_HOST | PostgreSQL host (localhost) |
| DB_PORT | PostgreSQL port (5432) |
| DB_USER | PostgreSQL user |
| DB_PASSWORD | PostgreSQL password |
| DB_NAME | Database name (employee_management) |

`.env` holds real credentials and is ignored by Git. No credentials are hardcoded in the code.

## Run the API

```
uvicorn app.main:app --reload --port 8002
```

Swagger documentation: http://127.0.0.1:8002/docs

## Run the tests

Tests use their own database and their own restricted PostgreSQL user, so the real data is never touched.

1. In pgAdmin create an empty database named `test_employee_management`.
2. Create the test user and give it that database only (run once, as the `postgres` user):

```sql
CREATE ROLE test_user LOGIN PASSWORD 'your_test_password';
ALTER DATABASE test_employee_management OWNER TO test_user;
REVOKE CONNECT ON DATABASE employee_management FROM PUBLIC;
```

3. Add the test settings to your `.env` file (see `.env.example`):

```
TEST_DB_NAME=test_employee_management
TEST_DB_USER=test_user
TEST_DB_PASSWORD=your_test_password
```

4. Install the test packages and run pytest:

```
pip install -r requirements-dev.txt
pytest -v
```

Safety checks: before it drops or truncates any table, `tests/conftest.py` asks PostgreSQL which database and user it is connected to. It stops with an error if the database name does not start with `test_` or if the user is a superuser. The tables are created automatically and reset with the same sample data before every test.


## API endpoints

### Employees
| Method | Endpoint | Description |
|---|---|---|
| GET | /employees | List employees. Optional: `department_id`, `skip`, `limit` |
| GET | /employees/{employee_id} | Get one employee |
| POST | /employees | Create employee |
| PUT | /employees/{employee_id} | Replace employee |
| PATCH | /employees/{employee_id} | Update some fields |
| DELETE | /employees/{employee_id} | Delete employee |
| GET | /employees/search?name= | Search by name |
| GET | /employees/salary?min=&max= | Employees within a salary range |
| GET | /employees/statistics | Total, average, min and max salary |
| GET | /employees/export | Download employees as a CSV file (streamed in small batches, so large tables do not fill the memory) |


### Departments
| Method | Endpoint | Description |
|---|---|---|
| GET | /departments | List departments |
| GET | /departments/{department_id} | Get one department |
| POST | /departments | Create department |
| PUT | /departments/{department_id} | Update department |
| DELETE | /departments/{department_id} | Delete department (blocked if it has employees) |
| GET | /departments/{department_id}/employees | Employees of a department |
| GET | /departments/{department_id}/salary-summary | Employee count, total, average, minimum and maximum salary of one department (calculated in PostgreSQL) |
| GET | /departments/statistics | Employee count and average salary per department |

Statistics are calculated inside PostgreSQL (COUNT, AVG, MIN, MAX).

## Status codes
200 OK, 201 Created, 204 Deleted, 400 Bad request (for example unknown department), 404 Not found, 409 Conflict (duplicate email or department name, department still has employees), 422 Validation error, 500 Database error, 503 Database connection failed.

## Notes
- Salary is stored as `NUMERIC(12,2)` and handled as `Decimal`. In JSON it appears as text, for example `"65000.00"`, so no precision is lost.
- `department_id` is mandatory for every employee (NOT NULL in the database, required in the model and in the schema).
- In PATCH, fields can be left out, but sending an explicit `null` for a field returns 422.


## Logs and exports
- `logs/app.log` records every request. `logs/error.log` records errors such as database failures. Logs contain only the type of error, never row values or passwords.
- `exports/` holds a sample CSV file downloaded from `/employees/export`.

## Project structure

```
employee_management/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── config.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   └── utils/
├── tests/
│   ├── conftest.py
│   ├── test_employees.py
│   └── test_departments.py
├── sql/
│   ├── schema.sql
│   └── sample_data.sql
├── docs/
├── logs/
├── exports/
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Documentation files
The `docs/` folder contains the Postman collection, the ER diagram and the API testing screenshots.