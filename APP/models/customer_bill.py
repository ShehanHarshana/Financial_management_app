from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.sql import func
from APP.database.database import Base

class CustomerBill(Base):
    __tablename__ = "customer_bills"

    bill_id = Column(Integer, primary_key=True, index=True)
    item_name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    paid_advance_amount = Column(Float, default=0.0)
    is_paid = Column(Boolean, default=False)
    date_and_time = Column(DateTime(timezone=True), server_default=func.now())

    owner_id = Column(Integer, ForeignKey("owner.owner_id", ondelete="CASCADE"), nullable=False)
    customer_id = Column(Integer, ForeignKey("customer.customer_id", ondelete="CASCADE"), nullable=False)