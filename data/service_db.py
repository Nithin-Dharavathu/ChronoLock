from sqlalchemy import select, insert, update, delete

from data.db_confige import engine
from data.model import services_table
from src.schema import ServiceClass, UpdateService

class serviceoperations:

    @staticmethod
    async def all_services():
        async with engine.connect() as conn:
            query = select(services_table)
            result = await conn.execute(query)
            data = result.mappings().all()
            return [dict(row) for row in data]

    @staticmethod
    async def service_detail(id: int):
        async with engine.connect() as conn:
            query = select(services_table).where(services_table.c.id == id)
            result = await conn.execute(query)
            data = result.mappings().first()
            return dict(data) if data else None

    @staticmethod
    async def create_service(data: ServiceClass):
        async with engine.begin() as conn:
            query = insert(services_table).values(
                **data.model_dump()
            )
            await conn.execute(query)
            return {
                "message" : "successfully created the service"
            }

    @staticmethod
    async def update_service(id: int, data: UpdateService):
        async with engine.begin() as conn:
            query = update(services_table).where(services_table.c.id == id).values(
                **data.model_dump(exclude_unset=True)
            )
            result = await conn.execute(query)
            return result.rowcount

    @staticmethod
    async def remove_service(id: int):
        async with engine.begin() as conn:
            query = delete(services_table).where(services_table.c.id == id)
            result = await conn.execute(query)
            return {
                "message" : "successfully deleted",
                "row deleted" : result.rowcount
                }
