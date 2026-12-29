from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.auth.service_routers import servicerouter
from src.auth.user_routers import userrouter
from data.db_confige import get_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting ChronoLock...")
    db = get_db()
    print("Database connected successfully!")
    yield
    print("ChronoLock stopped!")

app = FastAPI(title="Chronolock", version="1.0.0.0", description="concurrency-safe Reservation & payment Engine", lifespan=lifespan)

routers = [userrouter, servicerouter]

for router in routers:
    app.include_router(router)