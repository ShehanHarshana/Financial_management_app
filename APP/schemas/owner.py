from pydantic import BaseModel, EmailStr
from typing import Optional


class OwnerBase(BaseModel):
    first_name: str
    last_name: str
    g_mail: EmailStr
    business_name: str
    business_logo: Optional[str] = None


class OwnerCreate(OwnerBase):
    password: str


class OwnerResponse(OwnerBase):
    owner_id: int

    class Config:
        from_attributes = True