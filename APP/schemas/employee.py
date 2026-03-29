from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional


class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    g_mail: EmailStr
    address: str
    phone_number: int
    basic_salary: float
    standerd_working_days_per_month: int
    standerd_working_hours_per_day: int
    owner_id: int
    employee_image_url: Optional[str] = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):
    employee_id: int

    class Config:
        from_attributes = True