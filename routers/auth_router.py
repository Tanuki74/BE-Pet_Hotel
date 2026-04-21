from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from services.grpc_channel import get_auth_stub
from generated import pet_hotel_pb2

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

class LoginRequest(BaseModel):
    email: str
    password: str = Field(..., min_length=8, max_length=72)

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str = Field(..., min_length=8, max_length=72)
    role: Optional[str] = "customer"
    image: Optional[str] = None

class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    role: Optional[str] = None
    email_verified_at: Optional[str] = None
    image: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class LoginResponse(BaseModel):
    success: bool
    message: str
    access_token: str
    refresh_token: str
    user: UserResponse

@router.post("/login")
async def login(payload: LoginRequest):
    stub = get_auth_stub()
    response = stub.Login(pet_hotel_pb2.LoginRequest(
        email=payload.email,
        password=payload.password
    ))
    if not response.success:
        raise HTTPException(status_code=401, detail=response.message)
    return {
        "success": True,
        "access_token": response.access_token,
        "refresh_token": response.refresh_token,
        "user": {
            "id": response.user.id,
            "name": response.user.name,
            "email": response.user.email,
            "role": response.user.role,
            "email_verified_at": response.user.email_verified_at,
            "image": response.user.image,
            "created_at": response.user.created_at,
            "updated_at": response.user.updated_at
        }
    }

@router.post("/register")
async def register(payload: RegisterRequest):
    stub = get_auth_stub()
    response = stub.Register(pet_hotel_pb2.RegisterRequest(
        name=payload.name,
        email=payload.email,
        password=payload.password,
        role=payload.role or "customer",
        image=payload.image or ""
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    
    return {
        "success": True, 
        "user": {
            "id": response.user.id,
            "name": response.user.name,
            "email": response.user.email,
            "role": response.user.role,
            "email_verified_at": response.user.email_verified_at,
            "image": response.user.image,
            "created_at": response.user.created_at,
            "updated_at": response.user.updated_at
        }
    }

@router.post("/refresh")
async def refresh_token(refresh_token: str):
    stub = get_auth_stub()
    response = stub.RefreshToken(pet_hotel_pb2.RefreshTokenRequest(refresh_token=refresh_token))
    if not response.success:
        raise HTTPException(status_code=401, detail=response.message)
    return {
        "access_token": response.access_token,
        "refresh_token": response.refresh_token
    }

@router.post("/validate")
async def validate_token(token: str):
    stub = get_auth_stub()
    response = stub.ValidateToken(pet_hotel_pb2.ValidateTokenRequest(token=token))
    return {"valid": response.is_valid, "user_id": response.user_id}