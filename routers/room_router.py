from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
from services.grpc_channel import get_room_stub
from generated import pet_hotel_pb2

router = APIRouter(prefix="/api/v1/rooms", tags=["rooms"])

class RoomResponse(BaseModel):
    id: str
    room_number: str
    type: str
    price: float
    status: str
    description: Optional[str] = None
    image: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class CreateRoomRequest(BaseModel):
    room_number: str
    type: str
    price: float = Field(..., gt=0)
    status: Optional[str] = "available"
    description: Optional[str] = None
    image: Optional[str] = None

class UpdateRoomRequest(BaseModel):
    room_number: Optional[str] = None
    type: Optional[str] = None
    price: Optional[float] = None
    status: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None

@router.get("/{room_id}", response_model=RoomResponse)
async def get_room(room_id: str):
    stub = get_room_stub()
    response = stub.GetRoom(pet_hotel_pb2.GetRoomRequest(id=room_id))
    if not response.success:
        raise HTTPException(status_code=404, detail=response.message)
    return {
        "id": response.room.id,
        "room_number": response.room.room_number,
        "type": response.room.type,
        "price": response.room.price,
        "status": response.room.status,
        "description": response.room.description,
        "image": response.room.image,
        "created_at": response.room.created_at,
        "updated_at": response.room.updated_at
    }

@router.post("", response_model=RoomResponse)
async def create_room(payload: CreateRoomRequest):
    stub = get_room_stub()
    response = stub.CreateRoom(pet_hotel_pb2.CreateRoomRequest(
        room_number=payload.room_number,
        type=payload.type,
        price=payload.price,
        status=payload.status or "available",
        description=payload.description or "",
        image=payload.image or ""
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "id": response.room.id,
        "room_number": response.room.room_number,
        "type": response.room.type,
        "price": response.room.price,
        "status": response.room.status,
        "description": response.room.description,
        "image": response.room.image,
        "created_at": response.room.created_at,
        "updated_at": response.room.updated_at
    }

@router.get("", response_model=dict)
async def list_rooms(page: int = 1, limit: int = 10):
    stub = get_room_stub()
    response = stub.ListRooms(pet_hotel_pb2.ListRoomsRequest(page=page, limit=limit))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "rooms": [
            {
                "id": r.id,
                "room_number": r.room_number,
                "type": r.type,
                "price": r.price,
                "status": r.status,
                "description": r.description,
                "image": r.image,
                "created_at": r.created_at,
                "updated_at": r.updated_at
            } for r in response.rooms
        ],
        "total": response.total,
        "page": response.page,
        "limit": response.limit
    }

@router.put("/{room_id}", response_model=RoomResponse)
async def update_room(room_id: str, payload: UpdateRoomRequest):
    stub = get_room_stub()
    response = stub.UpdateRoom(pet_hotel_pb2.UpdateRoomRequest(
        id=room_id,
        room_number=payload.room_number or "",
        type=payload.type or "",
        price=payload.price if payload.price is not None else 0.0,
        status=payload.status or "",
        description=payload.description or "",
        image=payload.image or ""
    ))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {
        "id": response.room.id,
        "room_number": response.room.room_number,
        "type": response.room.type,
        "price": response.room.price,
        "status": response.room.status,
        "description": response.room.description,
        "image": response.room.image,
        "created_at": response.room.created_at,
        "updated_at": response.room.updated_at
    }

@router.delete("/{room_id}")
async def delete_room(room_id: str):
    stub = get_room_stub()
    response = stub.DeleteRoom(pet_hotel_pb2.DeleteRoomRequest(id=room_id))
    if not response.success:
        raise HTTPException(status_code=400, detail=response.message)
    return {"message": response.message}
