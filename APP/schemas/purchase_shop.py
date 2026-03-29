from pydantic import BaseModel
from typing import Optional

class PurchaseShopBase(BaseModel):
    shop_name: str
    shop_address: Optional[str] = None

class PurchaseShopCreate(PurchaseShopBase):
    pass

class PurchaseShopResponse(PurchaseShopBase):
    shop_id: int

    class Config:
        from_attributes = True