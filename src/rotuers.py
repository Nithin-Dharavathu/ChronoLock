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
        "description" : "concurrency-safe Reservation & payment Engine"
    }


@router.get("/headers", status_code=status.HTTP_200_OK)
async def headers_route(
    accept: Optional[str] = Header(default=None),
    content_type: Optional[str] = Header(default=None),
    user_agent: Optional[str] = Header(default=None),
    host: Optional[str] = Header(default=None)
    ):

    return{
        "Accept": accept,
        "Content-Type": content_type,
        "User-Agent": user_agent,
        "Host": host
    }


@router.get("/services", status_code=status.HTTP_200_OK)
async def get_all_services() -> list:
    data = await CrudService.all_services()
    if not data:
        raise HTTPException(
            status_code= 404,
            detail="NO SERVICES FOUND"
        )
    return data


@router.get("/services/{id}", status_code=status.HTTP_200_OK)
async def get_service_id_detail(id: int) -> dict:
    service = await CrudService.service_detail(id)
    if service is None:
        raise HTTPException(
            status_code=404,
            detail="SERVICE NOT FOUND"
        )
    return service


@router.post("/create_service", status_code=status.HTTP_201_CREATED)
async def create_service(service: ServiceClass) -> dict:
    new_service = await CrudService.create_service(service)

    return{
        "message" : "SERVICE SUCCESSFULLY CREATED",
        "Created_Service" : new_service
    }

@router.put("/edit_service/{id}", status_code=status.HTTP_200_OK)
async def modify_service(id:int, updated_service:UpdateService) -> dict:
    Edited_service = await CrudService.update_service(id, updated_service)
    if Edited_service == 0:
        raise HTTPException(
            status_code=404,
            detail="SERVICE NOT FOUND"
            )
    return{
        "Number of rows edited" : Edited_service,
        "message": "SERVICE SUCCESSFULLY UPDATED"
    }


@router.delete("/delte_service/{id}", status_code=status.HTTP_200_OK)
async def remove_service(id:int) -> dict:
    deleted_service = await CrudService.remove_service(id)
    if deleted_service["row deleted"]  == 0:
        raise HTTPException(
            status_code=404,
            detail="SERVICE NOT FOUND"
        )
    return{
        "message": "SERVICE SUCCESSFULLY DELETED",
        "Removed_Service" : deleted_service
    }