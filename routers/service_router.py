from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import Optional, List
from services.grpc_channel import get_service_management_stub
from generated import service_management_pb2
from app.jwt_helper import get_current_user # Asumsi helper ini ada untuk auth

router = APIRouter(prefix="/api/v1/services", tags=["services"])

class ServiceResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    price: float
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class CreateServiceRequest(BaseModel):
    name: str
    description: Optional[str] = None
    price: float = Field(..., gt=0)

class UpdateServiceRequest(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None

@router.get("", response_model=dict)
async def list_services():
    stub = get_service_management_stub()
    response = stub.ListServices(service_management_pb2.EmptyRequest())
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "success": True,
        "message": response.message,
        "data": [
            {
                "id": s.id,
                "name": s.name,
                "description": s.description,
                "price": s.price,
                "created_at": s.created_at,
                "updated_at": s.updated_at
            } for s in response.data
        ]
    }

@router.get("/{service_id}", response_model=dict)
async def get_service(service_id: str):
    stub = get_service_management_stub()
    response = stub.GetServiceById(service_management_pb2.ServiceIdRequest(id=service_id))
    if not response.success:
        raise HTTPException(status_code=404, detail=response.message)
    return {
        "success": True,
        "message": response.message,
        "data": {
            "id": response.data.id,
            "name": response.data.name,
            "description": response.data.description,
            "price": response.data.price,
            "created_at": response.data.created_at,
            "updated_at": response.data.updated_at
        }
    }

@router.post("", response_model=dict)
async def create_service(payload: CreateServiceRequest):
    # Di sini bisa ditambahkan pengecekan role admin jika diperlukan
    stub = get_service_management_stub()
    response = stub.CreateService(service_management_pb2.ServiceRequest(
        name=payload.name,
        description=payload.description or "",
        price=payload.price
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "success": True,
        "message": response.message,
        "data": {
            "id": response.data.id,
            "name": response.data.name,
            "description": response.data.description,
            "price": response.data.price,
            "created_at": response.data.created_at,
            "updated_at": response.data.updated_at
        }
    }

@router.put("/{service_id}", response_model=dict)
async def update_service(service_id: str, payload: UpdateServiceRequest):
    stub = get_service_management_stub()
    response = stub.UpdateService(service_management_pb2.UpdateServiceRequest(
        id=service_id,
        name=payload.name,
        description=payload.description,
        price=payload.price
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "success": True,
        "message": response.message,
        "data": {
            "id": response.data.id,
            "name": response.data.name,
            "description": response.data.description,
            "price": response.data.price,
            "created_at": response.data.created_at,
            "updated_at": response.data.updated_at
        }
    }

@router.delete("/{service_id}", response_model=dict)
async def delete_service(service_id: str):
    stub = get_service_management_stub()
    response = stub.DeleteService(service_management_pb2.ServiceIdRequest(id=service_id))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {"success": True, "message": response.message}
