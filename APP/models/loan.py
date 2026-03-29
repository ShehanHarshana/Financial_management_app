from sqlalchemy import Column, Integer, Float, String, Date
from APP.database.database import Base
import datetime


class Loan(Base):
    __tablename__ = 'loan'

    loan_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    bank_name = Column(String)
    loan_amount = Column(Float)
    annual_interest_rate = Column(Float)
    duration_years = Column(Integer)
    date = Column(Date, default=datetime.date.today)
    monthly_installment = Column(Float)
    monthly_interest = Column(Float)
