from pydantic import BaseModel
from datetime import date

class SalaryBase(BaseModel):
    employee_id: int
    attendance_id: int
    month: date
    allowances: float = 0.0
    is_paid: bool = False

class SalaryCreate(SalaryBase):
    pass

class SalaryResponse(SalaryBase):
    salary_id: int

    total_salary: float

    class Config:
        from_attributes = True