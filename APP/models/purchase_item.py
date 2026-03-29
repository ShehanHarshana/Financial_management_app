from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float
from APP.database.database import Base


class PurchaseItem(Base):
    __tablename__ = 'purchase_item'

    purchase_item_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    item_name = Column(String)
    quantity = Column(Integer)
    item_cost = Column(Float)
    date = Column(Date)
    shop_id = Column(Integer, ForeignKey('purchase_shop.shop_id'), nullable=False)
    owner_id = Column(Integer, ForeignKey('owner.owner_id'), nullable=False)
