from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Department, Employee
from app.schemas.employee import (
    EmployeeCreate,
    EmployeePatch,
    EmployeeResponse,
    EmployeeStatistics,
    EmployeeUpdate,
)
from app.utils.db_helpers import commit_or_rollback
from app.services.employee_service import write_employees_csv



router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("", response_model=list[EmployeeResponse])
def list_employees(
    department_id: int | None = Query(None, gt=0),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    query = select(Employee)
    if department_id is not None:
        query = query.where(Employee.department_id == department_id)
    query = query.order_by(Employee.employee_id).offset(skip).limit(limit)
    return db.scalars(query).all()


@router.get("/search", response_model=list[EmployeeResponse])
def search_employees(name: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    query = (
        select(Employee)
        .where(Employee.employee_name.ilike(f"%{name}%"))
        .order_by(Employee.employee_id)
    )
    return db.scalars(query).all()

@router.get("/statistics", response_model=EmployeeStatistics)
def employee_statistics(db: Session = Depends(get_db)):
    row = db.execute(
        select(
            func.count(Employee.employee_id),
            func.round(func.avg(Employee.salary), 2),
            func.min(Employee.salary),
            func.max(Employee.salary),
        )
    ).one()
    return {
        "total_employees": row[0],
        "average_salary": row[1],
        "min_salary": row[2],
        "max_salary": row[3],
    }
    
@router.get("/salary", response_model=list[EmployeeResponse])
def employees_by_salary(
    min_salary: float = Query(0, ge=0, alias="min"),
    max_salary: float | None = Query(None, gt=0, alias="max"),
    db: Session = Depends(get_db),
):
    if max_salary is not None and min_salary > max_salary:
        raise HTTPException(status_code=400, detail="min must not be greater than max")

    query = select(Employee).where(Employee.salary >= min_salary)
    if max_salary is not None:
        query = query.where(Employee.salary <= max_salary)
    return db.scalars(query.order_by(Employee.salary, Employee.employee_id)).all()

@router.get("/export")
def export_employees(db: Session = Depends(get_db)):
    employees = db.scalars(select(Employee).order_by(Employee.employee_id)).all()

    file_path = write_employees_csv(employees)
    return FileResponse(file_path, media_type="text/csv", filename=file_path.name)


@router.get("/{employee_id}", response_model=EmployeeResponse)

def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return employee


@router.post("", response_model=EmployeeResponse, status_code=201)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    if db.get(Department, payload.department_id) is None:
        raise HTTPException(status_code=400, detail=f"Department with id {payload.department_id} does not exist")

    existing = db.scalar(select(Employee).where(Employee.email == payload.email))
    if existing is not None:
        raise HTTPException(status_code=409, detail=f"Email '{payload.email}' already exists")

    employee = Employee(**payload.model_dump())
    db.add(employee)
    commit_or_rollback(db)
    db.refresh(employee)
    return employee 


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, payload: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")

    if db.get(Department, payload.department_id) is None:
        raise HTTPException(status_code=400, detail=f"Department with id {payload.department_id} does not exist")

    duplicate = db.scalar(
        select(Employee).where(Employee.email == payload.email, Employee.employee_id != employee_id)
    )
    if duplicate is not None:
        raise HTTPException(status_code=409, detail=f"Email '{payload.email}' already exists")

    for field, value in payload.model_dump().items():
        setattr(employee, field, value)
    employee.updated_at = datetime.now()

    commit_or_rollback(db)
    db.refresh(employee)
    return employee


@router.patch("/{employee_id}", response_model=EmployeeResponse)
def patch_employee(employee_id: int, payload: EmployeePatch, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")

    changes = {k: v for k, v in payload.model_dump(exclude_unset=True).items() if v is not None}
    if not changes:
        raise HTTPException(status_code=400, detail="Send at least one field to update")

    if "department_id" in changes and db.get(Department, changes["department_id"]) is None:
        raise HTTPException(status_code=400, detail=f"Department with id {changes['department_id']} does not exist")

    if "email" in changes:
        duplicate = db.scalar(
            select(Employee).where(Employee.email == changes["email"], Employee.employee_id != employee_id)
        )
        if duplicate is not None:
            raise HTTPException(status_code=409, detail=f"Email '{changes['email']}' already exists")

    for field, value in changes.items():
        setattr(employee, field, value)
    employee.updated_at = datetime.now()

    commit_or_rollback(db)
    db.refresh(employee)
    return employee


@router.delete("/{employee_id}", status_code=204)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    db.delete(employee)
    commit_or_rollback(db)