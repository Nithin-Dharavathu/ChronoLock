from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.rotuers import router as service_router
from data.db_confige import get_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting ChronoLock...")
    db = await get_db()
    print("Database connected successfully!")
    yield
    print("ChronoLock stopped!")

app = FastAPI(title="Chronolock", version="1.0.0.0", description="concurrency-safe Reservation & payment Engine", lifespan=lifespan)

app.include_router(service_router)