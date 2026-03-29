from pydantic import BaseModel
from datetime import date


class ExpenseBase(BaseModel):
    category: str
    amount: float
    date: date
    owner_id: int


class ExpenseCreate(ExpenseBase):
    pass


class ExpenseResponse(ExpenseBase):
    expense_id: int

    class Config:
        from_attributes = True