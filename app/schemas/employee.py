from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator
EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class EmployeeBase(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)
    employee_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=150, pattern=EMAIL_PATTERN)
    department_id: int = Field(..., gt=0)
    designation: str = Field(..., min_length=2, max_length=100)
    salary: Decimal = Field(..., gt=0, max_digits=12, decimal_places = 2)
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
    salary: Decimal | None = Field(None, gt=0, max_digits=12, decimal_places=2)
    joining_date: date | None = None

    @model_validator(mode="after")
    def reject_NULL_values(self):
        for name in self.model_fields_set:
            if getattr(self, name) is  None:
                raise ValueError(f"{name} cannot be a null value")
        return self

class EmployeeResponse(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)

    employee_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None


class EmployeeStatistics(BaseModel):
    total_employees: int
    average_salary: Decimal | None = None
    min_salary: Decimal | None = None
    max_salary: Decimal | None = None