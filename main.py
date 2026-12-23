from fastapi import FastAPI, Header, HTTPException, status
from typing import Optional
import json

from validation.ServiceClass import Service
from data.read_data import read_data

app = FastAPI(title="Chronolock", version="1.0.0.0", description="concurrency-safe Reservation & payment Engine")

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_point() -> dict:
    return{
        "status" : 200,
        "message" : "server running",
        "version" : "1.0.0.0",
        "description" : "concurrency-safe Reservation & payment Engine",
        "author" : "Nitin Dharavathu",
        "email" : "nithindharavath01@gmail.com",
    }

@app.get("/headers", status_code=status.HTTP_200_OK)
async def headers_route(
    accept: Optional[str] = Header(default=None),
    content_type: Optional[str] = Header(default=None),
    user_agent: Optional[str] = Header(default=None),
    host: Optional[str] = Header(default=None)):

    header_structure = {}

    header_structure["Accept"] = accept
    header_structure["Content-Type"] = content_type
    header_structure["User-Agent"] = user_agent
    header_structure["Host"] = host

    return header_structure

@app.get("/services", status_code=status.HTTP_200_OK)
async def get_all_services() -> list:
    services = read_data()
    return services

@app.get("/services/{id}", status_code=status.HTTP_200_OK)
async def get_service_id_detail(id: int) -> dict:
    data = read_data()
    for service in data:
        if id == service["id"]:
            return service
    raise HTTPException(
        status_code=404,
        detail="service not found"
    )

@app.post("/create_service", status_code=status.HTTP_201_CREATED)
async def create_service(service: Service) -> dict:
    data = read_data()
    service.id = len(data) + 1
    with open("data/data_temp.json", "w") as f:
        data.append(service.model_dump())
        json.dump(data, f, indent=4)
    return{
        "message" : "service created successfully",
        "service" : service}

@app.put("/edit_service/{id}", status_code=status.HTTP_200_OK)
async def edit_service(id:int, updated_service:Service) -> dict:
    data = read_data()
    for index, service in enumerate(data):
        if service["id"] == id:
            updated_data = updated_service.model_dump(exclude_unset=True)
            service.update(updated_data)
            service["id"] = id
            data[index] = service

            with open("data/data_temp.json", "w") as f:
                json.dump(data, f, indent=4)

            return{
                "message" : "sucessfully updated",
                "updated_service" : updated_service
            }
    raise HTTPException(
        status_code=404,
        detail="Service ID not found"
    )

@app.delete("/delte_service/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_service(id:int) -> dict:
    data = read_data()
    for index, service in enumerate(data):
        if id == service["id"]:
            data.pop(index)
            with open("data/data_temp.json", "w") as f:
                json.dump(data, f, indent=4)
            return{
                "message" : "deleted service",
                "service" : service
            }
    raise HTTPException(
        status_code=404,
        detail="Service ID not found"
    )