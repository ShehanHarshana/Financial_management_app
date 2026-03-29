from sqlalchemy import Column, Integer, ForeignKey, Date, Float, Boolean
from APP.database.database import Base


class Salary(Base):
    __tablename__ = 'salary'


    salary_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    employee_id = Column(Integer, ForeignKey('employee.employee_id'), nullable=False)
    attendance_id = Column(Integer, ForeignKey('attendance.attendance_id'), nullable=False)
    month = Column(Date)
    allowances = Column(Float, default=0.0)
    is_paid = Column(Boolean)