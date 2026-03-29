from sqlalchemy import Column, Integer, Date, Float, Boolean, ForeignKey
from APP.database.database import Base
import datetime


class LoanPayment(Base):
    __tablename__ = 'loan_payment'

    payment_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    date = Column(Date, default=datetime.date.today)
    amount_paid = Column(Float)
    is_fully_paid = Column(Boolean)
    owner_id = Column(Integer, ForeignKey('owner.owner_id'), nullable=False)
    loan_id = Column(Integer, ForeignKey('loan.loan_id'), nullable=False)