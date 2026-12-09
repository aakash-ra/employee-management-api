import csv
from datetime import datetime
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parents[2] / "exports"

def write_employees_csv(employees) -> Path:
    """Write the given employees to a new CSV file in exports/ and return its path."""
    EXPORT_DIR.mkdir(exist_ok=True)
    file_path = EXPORT_DIR / f"employees_{datetime.now():%Y%m%d_%H%M%S}.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["employee_id", "employee_name", "email", "department_id",
             "designation", "salary", "joining_date", "created_at", "updated_at"]
        )
        for e in employees:
            writer.writerow(
                [e.employee_id, e.employee_name, e.email, e.department_id,
                 e.designation, e.salary, e.joining_date, e.created_at, e.updated_at]
            )

    return file_path