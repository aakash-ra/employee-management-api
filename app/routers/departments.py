from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Department, Employee
from app.utils.db_helpers import commit_or_rollback
from app.schemas.department import (
    DepartmentCreate,
    DepartmentResponse,
    DepartmentStatistics,
    DepartmentUpdate,
    DepartmentSalarySummary
)
from app.schemas.employee import EmployeeResponse




router = APIRouter(prefix="/departments", tags=["Departments"])


@router.get("", response_model=list[DepartmentResponse])
def list_departments(db: Session = Depends(get_db)):
    query = select(Department).order_by(Department.department_id)
    return db.scalars(query).all()


@router.get("/statistics", response_model=list[DepartmentStatistics])
def department_statistics(db: Session = Depends(get_db)):
    query = (
        select(
            Department.department_id,
            Department.department_name,
            func.count(Employee.employee_id).label("employee_count"),
            func.round(func.avg(Employee.salary), 2).label("average_salary"),
        )
        .select_from(Department)
        .outerjoin(Employee, Employee.department_id == Department.department_id)
        .group_by(Department.department_id, Department.department_name)
        .order_by(Department.department_id)
    )
    return [
        {
            "department_id": r.department_id,
            "department_name": r.department_name,
            "employee_count": r.employee_count,
            "average_salary": r.average_salary,
        }
        for r in db.execute(query).all()
    ]


@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")
    return department


@router.post("", response_model=DepartmentResponse, status_code=201)
def create_department(payload: DepartmentCreate, db: Session = Depends(get_db)):
    existing = db.scalar(
        select(Department).where(func.lower(Department.department_name) == payload.department_name.lower())
    )
    if existing is not None:
        raise HTTPException(status_code=409, detail=f"Department '{payload.department_name}' already exists")

    department = Department(department_name=payload.department_name)
    db.add(department)
    commit_or_rollback(db)
    db.refresh(department)
    return department



@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(department_id: int, payload: DepartmentUpdate, db: Session = Depends(get_db)):
    department = db.get(Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")

    duplicate = db.scalar(
        select(Department).where(
            func.lower(Department.department_name) == payload.department_name.lower(),
            Department.department_id != department_id,
        )
    )
    if duplicate is not None:
        raise HTTPException(status_code=409, detail=f"Department '{payload.department_name}' already exists")

    department.department_name = payload.department_name
    commit_or_rollback(db)
    db.refresh(department)
    return department



@router.delete("/{department_id}", status_code=204)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")

    employee_count = db.scalar(
        select(func.count()).select_from(Employee).where(Employee.department_id == department_id)
    )
    if employee_count > 0:
        raise HTTPException(
            status_code=409,
            detail=f"Cannot delete department: {employee_count} employee(s) still belong to it",
        )

    db.delete(department)
    commit_or_rollback(db)



@router.get("/{department_id}/employees", response_model=list[EmployeeResponse])
def list_department_employees(department_id: int, db: Session = Depends(get_db)):
    if db.get(Department, department_id) is None:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")
    query = select(Employee).where(Employee.department_id == department_id).order_by(Employee.employee_id)
    return db.scalars(query).all()



@router.get("/{department_id}/salary-summary", response_model=DepartmentSalarySummary)
def department_salary_summary(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    summary = db.execute(
        select(
            func.count(Employee.employee_id).label("employee_count"),
            func.sum(Employee.salary).label("total_salary"),
            func.round(func.avg(Employee.salary), 2).label("average_salary"),
            func.min(Employee.salary).label("min_salary"),
            func.max(Employee.salary).label("max_salary"),
        ).where(Employee.department_id == department_id)
    ).one()

    return DepartmentSalarySummary(
        department_id=department.department_id,
        department_name=department.department_name,
        employee_count=summary.employee_count,
        total_salary=summary.total_salary,
        average_salary=summary.average_salary,
        min_salary=summary.min_salary,
        max_salary=summary.max_salary,
    )