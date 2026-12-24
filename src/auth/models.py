from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from data.base import Base

class Users(Base):

    __tablename__ = "users"

    name = Column(String, nullable=False)
    email = Column(String, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

users_table = Users.__table__
