from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from services.grpc_channel import get_grpc_channel
from generated import profile_pb2, profile_pb2_grpc
import grpc

router = APIRouter(prefix="/api/v1/profile", tags=["Profile"])

class ProfileUpdateRequest(BaseModel):
    name: str
    phone: Optional[str] = ""
    address: Optional[str] = ""
    image: Optional[str] = ""

class ProfileResponse(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    address: str
    image: str

@router.get("/{user_id}", response_model=ProfileResponse)
def get_profile(user_id: str):
    try:
        with get_grpc_channel() as channel:
            stub = profile_pb2_grpc.ProfileServiceStub(channel)
            request = profile_pb2.GetProfileRequest(id=user_id)
            response = stub.GetProfile(request)
            
            if not response.profile.id:
                raise HTTPException(status_code=404, detail="Profile not found")
                
            return {
                "id": response.profile.id,
                "name": response.profile.name,
                "email": response.profile.email,
                "phone": response.profile.phone,
                "address": response.profile.address,
                "image": response.profile.image
            }
    except grpc.RpcError as e:
        if e.code() == grpc.StatusCode.NOT_FOUND:
            raise HTTPException(status_code=404, detail="Profile not found")
        raise HTTPException(status_code=500, detail=f"gRPC Error: {e.details()}")

@router.put("/{user_id}", response_model=ProfileResponse)
def update_profile(user_id: str, profile_data: ProfileUpdateRequest):
    try:
        with get_grpc_channel() as channel:
            stub = profile_pb2_grpc.ProfileServiceStub(channel)
            request = profile_pb2.UpdateProfileRequest(
                id=user_id,
                name=profile_data.name,
                phone=profile_data.phone or "",
                address=profile_data.address or "",
                image=profile_data.image or ""
            )
            response = stub.UpdateProfile(request)
            
            if not response.profile.id:
                raise HTTPException(status_code=404, detail="Profile update failed")
                
            return {
                "id": response.profile.id,
                "name": response.profile.name,
                "email": response.profile.email,
                "phone": response.profile.phone,
                "address": response.profile.address,
                "image": response.profile.image
            }
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=f"gRPC Error: {e.details()}")
