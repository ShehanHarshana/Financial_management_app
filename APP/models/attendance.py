from sqlalchemy import Column, Integer, ForeignKey, DateTime
from APP.database.database import Base
import datetime


class Attendance(Base):
    __tablename__="attendance"

    attendance_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, index=True)
    total_hours_worked = Column(Integer, index=True)
    date = Column(DateTime, default=datetime.datetime.utcnow)

    employee_id = Column(Integer, ForeignKey('employee.employee_id'), nullable=False)

