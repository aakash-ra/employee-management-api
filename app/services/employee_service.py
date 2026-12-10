import csv
import io
from sqlalchemy import select
from app.database import SessionLocal
from app.models import Employee

COLUMNS = ["employee_id", "employee_name", "email", "department_id",
           "designation", "salary", "joining_date", "created_at", "updated_at"]

def stream_employees_csv():
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(COLUMNS)
    yield buffer.getvalue()

    with SessionLocal() as db:
        query = select(Employee).order_by(Employee.employee_id).execution_options(yield_per=100)
        for e in db.scalars(query):
            buffer.seek(0)
            buffer.truncate(0)
            writer.writerow([e.employee_id, e.employee_name, e.email, e.department_id,
                             e.designation, e.salary, e.joining_date, e.created_at, e.updated_at])
            yield buffer.getvalue()