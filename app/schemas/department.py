from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class DepartmentBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    department_name: str = Field(..., min_length=2, max_length=100)


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    model_config = ConfigDict(from_attributes=True)

    department_id: int
    created_at: datetime | None = None




class DepartmentStatistics(BaseModel):
    department_id: int
    department_name: str
    employee_count: int
    average_salary: Decimal | None = None


class DepartmentSalarySummary(BaseModel):
    department_id: int
    department_name: str
    employee_count: int
    total_salary: Decimal | None = None
    average_salary: Decimal | None = None
    min_salary: Decimal | None = None
    max_salary: Decimal | None = None