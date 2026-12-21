from fastapi import FastAPI

app = FastAPI(title="Chronolock", version="1.0.0.0", description="concurrency-safe Reservation & payment Engine")

@app.get("/health")
async def health_point() -> dict:
    return{
        "status" : 200,
        "message" : "server running"
    }