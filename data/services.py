from model import Services, engine
from sqlalchemy import select, insert, update, delete

from src.schema import Service, UpdateService

services = Services.__table__

async def all_services():
    async with engine.connect() as conn:
        query = select(services)
        result = await conn.execute(query)
        return result.mappings().all()

async def service_detail(id):
    async with engine.connect() as conn:
        query = select(services).where(services.c.id == id)
        result = await conn.execute(query)

        data = result.mapping().first()
        return dict(data) if data else None

async def create_service(data: Service):
    async with engine.begin() as conn:
        query = insert(Service).values(
            **data.model_dump()
        )
        result = await conn.execute(query)
        return {
            "message" : "successfully created the service"
        }

async def update_service(id:int, data:UpdateService):
    async with engine.begin() as conn:
        query = update(UpdateService).where(services.c.id == id).values(
            **data.model_dump(exclude_unset=True)
        )
        result = await conn.execute(query)
        return result.rowcount

async def remove_service(id):
    async with engine.begin() as conn:
        query = delete(services).where(services.c.id == id)
        result = await conn.execute(query)
        return {
            "message" : "successfully deleted",
            "row deleted" : result.rowcount
            }
