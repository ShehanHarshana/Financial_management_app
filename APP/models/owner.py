from sqlalchemy import Column, Integer, String
from APP.database.database import Base

class Owner(Base):
    __tablename__ = "owner"

    owner_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    first_name = Column(String)
    last_name = Column(String)
    g_mail = Column(String)
    password = Column(String)
    business_name = Column(String)
    business_logo = Column(String)
