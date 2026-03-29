from sqlalchemy import Column, Integer, String
from APP.database.database import Base

class Customer(Base):
    __tablename__ = "customer"

    customer_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    customer_first_name = Column(String)
    customer_last_name = Column(String)
    address = Column(String)
    phone_number = Column(String)
    g_mail = Column(String)
