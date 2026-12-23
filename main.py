from fastapi import FastAPI
from src.rotuers import router as service_router

app = FastAPI(title="Chronolock", version="1.0.0.0", description="concurrency-safe Reservation & payment Engine")

app.include_router(service_router)