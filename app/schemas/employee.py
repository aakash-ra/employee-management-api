from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field
EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class EmployeeBase(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)
    employee_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=150, pattern=EMAIL_PATTERN)
    department_id: int = Field(..., gt=0)
    designation: str = Field(..., min_length=2, max_length=100)
    salary: float = Field(..., gt=0, le=9999999999)
    joining_date: date


class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(EmployeeBase):
    pass

class EmployeePatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    employee_name: str | None = Field(None, min_length=2, max_length=100)
    email: str | None = Field(None, max_length=150, pattern=EMAIL_PATTERN)
    department_id: int | None = Field(None, gt=0)
    designation: str | None = Field(None, min_length=2, max_length=100)
    salary: float | None = Field(None, gt=0, le=9999999999)
    joining_date: date | None = None


class EmployeeResponse(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)

    employee_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None


class EmployeeStatistics(BaseModel):
    total_employees: int
    average_salary: float | None = None
    min_salary: float | None = None
    max_salary: float | None = None