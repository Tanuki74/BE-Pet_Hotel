"""
FastAPI Router untuk Room View endpoints (Customer).
Gateway REST -> panggil gRPC RoomViewService.
Fitur 3 Customer: Lihat Daftar Kamar Tersedia
"""
import os
import grpc
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from generated import room_view_pb2, room_view_pb2_grpc

router = APIRouter(prefix="/api/rooms", tags=["Room View"])

GRPC_ROOM_VIEW_HOST = os.getenv("GRPC_ROOM_VIEW_HOST", "localhost:50054")


def get_grpc_stub():
    channel = grpc.insecure_channel(GRPC_ROOM_VIEW_HOST)
    return room_view_pb2_grpc.RoomViewServiceStub(channel)


def room_to_dict(room) -> dict:
    return {
        "id": room.id,
        "name": room.name,
        "description": room.description,
        "capacity": room.capacity,
        "price_per_day": room.price_per_day,
        "pet_type": room.pet_type,
        "facilities": list(room.facilities),
        "photos": list(room.photos),
        "is_available": room.is_available,
        "status": room.status,
        "created_at": room.created_at,
    }


@router.get("/")
def get_available_rooms(
    pet_type: Optional[str] = Query(None, description="cat|dog|bird|all"),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    sort_by: Optional[str] = Query(None, description="price_asc|price_desc"),
):
    """Public endpoint - tidak perlu login."""
    stub = get_grpc_stub()
    req = room_view_pb2.GetRoomsRequest(
        pet_type=pet_type or "",
        min_price=min_price or 0,
        max_price=max_price or 0,
        sort_by=sort_by or "",
    )
    resp = stub.GetAvailableRooms(req)
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "count": resp.count,
        "data": [room_to_dict(r) for r in resp.data]
    }


@router.get("/{room_id}")
def get_room_detail(room_id: str):
    stub = get_grpc_stub()
    resp = stub.GetRoomById(room_view_pb2.RoomIdRequest(id=room_id))
    if not resp.success:
        raise HTTPException(404, resp.message)
    return {"success": True, "data": room_to_dict(resp.data)}
