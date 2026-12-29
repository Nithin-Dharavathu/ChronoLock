from sqlalchemy import select, insert, delete, update

from data.db_confige import engine
from data.model import users_table
from src.schema import UserDetails

class useroperations:

    @staticmethod
    async def create_user(userdetails: UserDetails) -> dict:
        async with engine.begin() as conn:
            query = insert(users_table).values(
                userdetails
            )
            await conn.execute(query)
            return{
                "message" : "user sucessfully created"
            }

    @staticmethod
    async def get_user_details(email: str):
        async with engine.connect() as conn:
            query = select(users_table).where(users_table.c.email == email)
            result = await conn.execute(query)
            data = result.mappings().first()
            return dict(data) if data else None

    @staticmethod
    async def user_check(email: str) -> bool:
        async with engine.connect() as conn:
            query = select(users_table).where(users_table.c.email == email)
            result = await conn.execute(query)
            data = result.mappings().first()
            if data is None:
                return False
            else:
                return True

    @staticmethod
    async def get_hashed_password(email: str) -> str | None :
        async with engine.connect() as conn:
            query = select(users_table.c.password).where(users_table.c.email == email)
            result = await conn.execute(query)
            password = result.scalar_one_or_none()
            return password