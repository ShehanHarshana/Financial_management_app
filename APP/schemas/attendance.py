from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AttendanceBase(BaseModel):
    total_hours_worked: int
    employee_id: int
    date: Optional[datetime] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceResponse(AttendanceBase):
    attendance_id: int

    class Config:
        from_attributes = True