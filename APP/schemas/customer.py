from pydantic import BaseModel, EmailStr


class CustomerBase(BaseModel):
    customer_first_name: str
    customer_last_name: str
    address: str
    phone_number: str
    g_mail: EmailStr


class CustomerCreate(CustomerBase):
    pass


class CustomerResponse(CustomerBase):
    customer_id: int
    owner_id: int

    class Config:
        from_attributes = True