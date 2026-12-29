from sqlalchemy import select, insert, delete, update

from data.db_confige import engine
from data.model import users_table
from src.schema import UserDetails

class useroperations:

    @staticmethod
    async def create_user(userdetails: UserDetails) -> dict:
        async with engine.begin() as conn:
            query = insert(users_table).values(
                **userdetails.model_dump()
            )
            await conn.execute(query)
            return{
                "message" : "user sucessfully created"
            }

    @staticmethod
    async def get_user_details(email: str, password: str):
        async with engine.connect() as conn:
            query = select(users_table).where(users_table.c.email == email, users_table.c.password == password)
            result = await conn.execute(query)
            data = result.mappings().first()
            return dict(data) if data else None

    @staticmethod
    async def delete_user() -> dict:
        pass
