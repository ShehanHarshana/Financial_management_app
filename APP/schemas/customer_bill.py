from typing import Optional

from pydantic import BaseModel, computed_field
from datetime import datetime


class CustomerBillBase(BaseModel):
    item_name: str
    quantity: int
    unit_price: float
    paid_advance_amount: float = 0.0
    is_paid: bool = False
    customer_id: int
    owner_id: int

class CustomerBillCreate(CustomerBillBase):
    pass

class CustomerBillResponse(CustomerBillBase):
    bill_id: int
    date_and_time: datetime

    @computed_field
    @property
    def total_price(self) -> float:

        return self.quantity * self.unit_price

    @computed_field
    @property
    def balance_amount(self) -> float:

        return (self.quantity * self.unit_price) - self.paid_advance_amount

    class Config:
        from_attributes = True

class CustomerBillUpdate(BaseModel):
    paid_advance_amount: Optional[float] = None
    is_paid: Optional[bool] = False