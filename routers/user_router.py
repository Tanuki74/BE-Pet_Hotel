from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
from services.grpc_channel import get_user_stub
from generated import pet_hotel_pb2

router = APIRouter(prefix="/api/v1/users", tags=["users"])

class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    role: Optional[str] = None
    email_verified_at: Optional[str] = None
    image: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class CreateUserRequest(BaseModel):
    name: str
    email: str
    password: str = Field(..., min_length=8, max_length=72)
    role: Optional[str] = "customer"
    image: Optional[str] = None

class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    image: Optional[str] = None

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    stub = get_user_stub()
    response = stub.GetUser(pet_hotel_pb2.GetUserRequest(id=user_id))
    if not response.success:
        raise HTTPException(status_code=404, detail=response.message)
    return {
        "id": response.user.id,
        "name": response.user.name,
        "email": response.user.email,
        "role": response.user.role,
        "email_verified_at": response.user.email_verified_at,
        "image": response.user.image,
        "created_at": response.user.created_at,
        "updated_at": response.user.updated_at
    }

@router.post("", response_model=UserResponse)
async def create_user(payload: CreateUserRequest):
    stub = get_user_stub()
    response = stub.CreateUser(pet_hotel_pb2.CreateUserRequest(
        name=payload.name,
        email=payload.email,
        password=payload.password,
        role=payload.role or "customer",
        image=payload.image or ""
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "id": response.user.id,
        "name": response.user.name,
        "email": response.user.email,
        "role": response.user.role,
        "email_verified_at": response.user.email_verified_at,
        "image": response.user.image,
        "created_at": response.user.created_at,
        "updated_at": response.user.updated_at
    }

@router.get("", response_model=dict)
async def list_users(page: int = 1, limit: int = 10):
    stub = get_user_stub()
    response = stub.ListUsers(pet_hotel_pb2.ListUsersRequest(page=page, limit=limit))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "users": [
            {
                "id": u.id,
                "name": u.name,
                "email": u.email,
                "role": u.role,
                "email_verified_at": u.email_verified_at,
                "image": u.image,
                "created_at": u.created_at,
                "updated_at": u.updated_at
            } for u in response.users
        ],
        "total": response.total,
        "page": response.page,
        "limit": response.limit
    }

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, payload: UpdateUserRequest):
    stub = get_user_stub()
    response = stub.UpdateUser(pet_hotel_pb2.UpdateUserRequest(
        id=user_id,
        name=payload.name or "",
        email=payload.email or "",
        role=payload.role or "",
        image=payload.image or ""
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "id": response.user.id,
        "name": response.user.name,
        "email": response.user.email,
        "role": response.user.role,
        "email_verified_at": response.user.email_verified_at,
        "image": response.user.image,
        "created_at": response.user.created_at,
        "updated_at": response.user.updated_at
    }

@router.delete("/{user_id}")
async def delete_user(user_id: str):
    stub = get_user_stub()
    response = stub.DeleteUser(pet_hotel_pb2.DeleteUserRequest(id=user_id))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {"message": response.message}
