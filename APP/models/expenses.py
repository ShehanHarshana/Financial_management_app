from sqlalchemy import Column, Integer, String , Date, Float, ForeignKey
from APP.database.database import Base
import datetime

class Expenses(Base):
    __tablename__ = 'expenses'

    expense_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    category = Column(String)
    amount = Column(Float)
    date = Column(Date, default=datetime.date.today)

    owner_id = Column(Integer, ForeignKey('owner.owner_id', ondelete="CASCADE"), nullable=False)