from sqlalchemy import Column, Integer, String
from APP.database.database import Base


class PurchaseShop(Base):
    __tablename__ = 'purchase_shop'

    shop_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    shop_name = Column(String)
    shop_address = Column(String)
