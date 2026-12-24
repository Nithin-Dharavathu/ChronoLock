from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String

class Base(DeclarativeBase):
    pass

class Services(Base):

    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    price = Column(Integer, nullable=False)
    staff = Column(String(20), nullable=True)
    description = Column(String(20), nullable=True)
    experience = Column(String(20), nullable=True)  


services_table = Services.__table__