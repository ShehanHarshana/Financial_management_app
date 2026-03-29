from pydantic import BaseModel
import datetime
from typing import Optional

class PurchaseItemBase(BaseModel):
    item_name: str
    quantity: int
    item_cost: float
    date: Optional[datetime.date] = None
    shop_id: int
    owner_id: int

class PurchaseItemCreate(PurchaseItemBase):
    pass

class PurchaseItemResponse(PurchaseItemBase):
    purchase_item_id: int

    class Config:
        from_attributes = True