from pydantic import BaseModel
import datetime
from typing import Optional


class LoanPaymentBase(BaseModel):
    amount_paid: float
    is_fully_paid: bool = False
    owner_id: int
    loan_id: int
    date: Optional[datetime.date] = None


class LoanPaymentCreate(LoanPaymentBase):
    pass


class LoanPaymentResponse(LoanPaymentBase):
    payment_id: int

    class Config:
        from_attributes = True
