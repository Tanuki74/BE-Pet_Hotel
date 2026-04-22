"""
FastAPI Router untuk Booking endpoints.
Gateway REST -> panggil gRPC BookingService.
Fitur 4 Admin: Approve/Reject Booking
"""
import os
import grpc
from fastapi import APIRouter, HTTPException, Depends, Header, Query
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from typing import Optional, List
from datetime import date

from generated import booking_pb2, booking_pb2_grpc
from app.jwt_helper import verify_token, is_admin, get_user_id

router = APIRouter(prefix="/api/bookings", tags=["Booking"])
security = HTTPBearer()

GRPC_BOOKING_HOST = os.getenv("GRPC_BOOKING_HOST", "localhost:50052")


# ==================== Pydantic Models ====================

class AdditionalServiceIn(BaseModel):
    service_id: str = ""
    service_name: str
    price: float


class CreateBookingRequest(BaseModel):
    pet_id: str
    pet_name: str
    pet_type: str
    room_id: str
    room_name: str
    price_per_day: float
    check_in_date: str  # YYYY-MM-DD
    check_out_date: str
    additional_services: List[AdditionalServiceIn] = []
    special_notes: str = ""


class RejectBookingRequest(BaseModel):
    rejection_reason: str


class UpdateStatusRequest(BaseModel):
    status: str  # checked_in | checked_out | cancelled


# ==================== Dependencies ====================

def get_current_user(authorization: str = Header(None)) -> dict:
    if not authorization:
        raise HTTPException(401, "Tidak ada token")
    try:
        return verify_token(authorization)
    except Exception as e:
        raise HTTPException(401, f"Token tidak valid: {e}")


def require_admin(user: dict = Depends(get_current_user)) -> dict:
    if not is_admin(user):
        raise HTTPException(403, "Akses khusus admin")
    return user


def get_grpc_stub():
    """Buka koneksi ke gRPC Booking Service."""
    channel = grpc.insecure_channel(GRPC_BOOKING_HOST)
    return booking_pb2_grpc.BookingServiceStub(channel)


def proto_to_dict(booking) -> dict:
    """Convert proto Booking ke dict Python untuk response JSON."""
    return {
        "id": booking.id,
        "customer_id": booking.customer_id,
        "customer_name": booking.customer_name,
        "customer_email": booking.customer_email,
        "pet_id": booking.pet_id,
        "pet_name": booking.pet_name,
        "pet_type": booking.pet_type,
        "room_id": booking.room_id,
        "room_name": booking.room_name,
        "check_in_date": booking.check_in_date,
        "check_out_date": booking.check_out_date,
        "total_days": booking.total_days,
        "price_per_day": booking.price_per_day,
        "additional_services": [
            {"service_id": s.service_id, "service_name": s.service_name, "price": s.price}
            for s in booking.additional_services
        ],
        "total_price": booking.total_price,
        "special_notes": booking.special_notes,
        "status": booking.status,
        "rejection_reason": booking.rejection_reason,
        "approved_by": booking.approved_by,
        "approved_at": booking.approved_at,
        "payment_status": booking.payment_status,
        "created_at": booking.created_at,
        "updated_at": booking.updated_at,
    }


# ==================== CUSTOMER ENDPOINTS ====================

@router.post("/")
def create_booking(body: CreateBookingRequest, user: dict = Depends(get_current_user)):
    stub = get_grpc_stub()
    req = booking_pb2.CreateBookingRequest(
        customer_id=get_user_id(user),
        customer_name=user.get("name", ""),
        customer_email=user.get("email", ""),
        pet_id=body.pet_id,
        pet_name=body.pet_name,
        pet_type=body.pet_type,
        room_id=body.room_id,
        room_name=body.room_name,
        price_per_day=body.price_per_day,
        check_in_date=body.check_in_date,
        check_out_date=body.check_out_date,
        additional_services=[
            booking_pb2.AdditionalService(
                service_id=s.service_id,
                service_name=s.service_name,
                price=s.price
            ) for s in body.additional_services
        ],
        special_notes=body.special_notes,
    )
    resp = stub.CreateBooking(req)
    if not resp.success:
        raise HTTPException(400, resp.message)
    return {"success": True, "message": resp.message, "data": proto_to_dict(resp.data)}


@router.get("/my-bookings")
def get_my_bookings(user: dict = Depends(get_current_user)):
    stub = get_grpc_stub()
    req = booking_pb2.GetMyBookingsRequest(customer_id=get_user_id(user))
    resp = stub.GetMyBookings(req)
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "count": resp.count,
        "data": [proto_to_dict(b) for b in resp.data]
    }


@router.put("/{booking_id}/cancel")
def cancel_booking(booking_id: str, user: dict = Depends(get_current_user)):
    stub = get_grpc_stub()
    resp = stub.CancelBooking(booking_pb2.BookingIdRequest(id=booking_id))
    if not resp.success:
        raise HTTPException(400, resp.message)
    return {"success": True, "message": resp.message, "data": proto_to_dict(resp.data)}


# ==================== ADMIN ENDPOINTS - FITUR 4 ====================

@router.get("/")
def get_all_bookings(
    status: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    admin: dict = Depends(require_admin)
):
    stub = get_grpc_stub()
    req = booking_pb2.GetAllBookingsRequest(
        status=status or "",
        start_date=start_date or "",
        end_date=end_date or ""
    )
    resp = stub.GetAllBookings(req)
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "count": resp.count,
        "data": [proto_to_dict(b) for b in resp.data]
    }


@router.get("/pending")
def get_pending_bookings(admin: dict = Depends(require_admin)):
    stub = get_grpc_stub()
    resp = stub.GetPendingBookings(booking_pb2.EmptyRequest())
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "count": resp.count,
        "data": [proto_to_dict(b) for b in resp.data]
    }


@router.put("/{booking_id}/approve")
def approve_booking(booking_id: str, admin: dict = Depends(require_admin)):
    stub = get_grpc_stub()
    req = booking_pb2.ApproveBookingRequest(
        id=booking_id,
        admin_id=get_user_id(admin)
    )
    resp = stub.ApproveBooking(req)
    if not resp.success:
        raise HTTPException(400, resp.message)
    return {"success": True, "message": resp.message, "data": proto_to_dict(resp.data)}


@router.put("/{booking_id}/reject")
def reject_booking(
    booking_id: str,
    body: RejectBookingRequest,
    admin: dict = Depends(require_admin)
):
    stub = get_grpc_stub()
    req = booking_pb2.RejectBookingRequest(
        id=booking_id,
        admin_id=get_user_id(admin),
        rejection_reason=body.rejection_reason
    )
    resp = stub.RejectBooking(req)
    if not resp.success:
        raise HTTPException(400, resp.message)
    return {"success": True, "message": resp.message, "data": proto_to_dict(resp.data)}


@router.put("/{booking_id}/status")
def update_status(
    booking_id: str,
    body: UpdateStatusRequest,
    admin: dict = Depends(require_admin)
):
    stub = get_grpc_stub()
    req = booking_pb2.UpdateStatusRequest(id=booking_id, status=body.status)
    resp = stub.UpdateBookingStatus(req)
    if not resp.success:
        raise HTTPException(400, resp.message)
    return {"success": True, "message": resp.message, "data": proto_to_dict(resp.data)}


@router.get("/{booking_id}")
def get_booking_by_id(booking_id: str, user: dict = Depends(get_current_user)):
    stub = get_grpc_stub()
    resp = stub.GetBookingById(booking_pb2.BookingIdRequest(id=booking_id))
    if not resp.success:
        raise HTTPException(404, resp.message)

    # Customer hanya bisa lihat booking miliknya sendiri
    if not is_admin(user) and resp.data.customer_id != get_user_id(user):
        raise HTTPException(403, "Akses ditolak")

    return {"success": True, "data": proto_to_dict(resp.data)}
