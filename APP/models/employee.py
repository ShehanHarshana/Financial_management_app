from sqlalchemy import Column, Integer, String, column, Float, ForeignKey
from APP.database.database import Base


class Employee(Base):
    __tablename__ = 'employee'

    employee_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    employee_image_url = Column(String)
    g_mail = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    address = Column(String)
    phone_number = Column(String)
    basic_salary = Column(Float)
    standerd_working_days_per_month = Column(Integer)
    standerd_working_hours_per_day = Column(Integer)

    owner_id = Column(Integer, ForeignKey('owner.owner_id'), nullable=False)


