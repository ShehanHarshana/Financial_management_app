from typing import Optional
from pydantic import BaseModel
import datetime


class Loan(BaseModel):
    bank_name : str
    loan_amount : float
    annual_interest_rate : float
    duration_years : int
    date : Optional[datetime.date] = None

class LoanCreate(Loan):

    pass

class LoanResponse(Loan):
    loan_id: int

    class Config:
        from_attributes = True
