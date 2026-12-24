from typing import Optional
from fastapi import APIRouter, HTTPException, Header, status

from data.services import CrudService
from src.schema import ServiceClass, UpdateService

router = APIRouter()

@router.get("/health", status_code=status.HTTP_200_OK)
async def health_point() -> dict:
    return{
        "status" : 200,
        "message" : "server running",
        "version" : "1.0.0.0",
        "description" : "concurrency-safe Reservation & payment Engine",
        "author" : "Nithin Dharavathu",
        "email" : "nithindharavath01@gmail.com",
    }


@router.get("/headers", status_code=status.HTTP_200_OK)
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


@router.get("/services", status_code=status.HTTP_200_OK)
async def get_all_services() -> list:
    data = await CrudService.all_services()
    return data


@router.get("/services/{id}", status_code=status.HTTP_200_OK)
async def get_service_id_detail(id: int) -> dict:
    data = await CrudService.service_detail(id)
    return data
    raise HTTPException(
        status_code=404,
        detail="service not found"
    )


@router.post("/create_service", status_code=status.HTTP_201_CREATED)
async def create_service(service: ServiceClass) -> dict:
    new_service = await CrudService.create_service(service)
    return new_service
    raise HTTPException(
        status_code=201,
        detail=f"sucessfully created {service}"
    )


@router.put("/edit_service/{id}", status_code=status.HTTP_202_ACCEPTED)
async def edit_service(id:int, updated_service:UpdateService) -> int:
    edited_values = await CrudService.update_service(id, updated_service)
    return edited_values
    raise HTTPException(
        status_code=404,
        detail="Service ID not found"
    )


@router.delete("/delte_service/{id}", status_code=status.HTTP_200_OK)
async def delete_service(id:int) -> dict:
    deleted_service = await CrudService.remove_service(id)
    return deleted_service
    raise HTTPException(
        status_code=404,
        detail="Service ID not found"
    )