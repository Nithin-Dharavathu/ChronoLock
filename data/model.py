import asyncio

from db_confige import engine
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import DeclarativeBase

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

async def create_tables():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        print("Tables created successfully!")

    except Exception as e:
        print("Table creation failed:", repr(e))
        raise

asyncio.run(create_tables())