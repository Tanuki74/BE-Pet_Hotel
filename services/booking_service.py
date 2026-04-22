"""
gRPC implementation untuk BookingService.
Fitur 4 Admin: Approve/Reject Booking
"""
import grpc
from datetime import datetime
from database.supabase_client import get_supabase

# Import dari generated proto (akan di-generate dengan grpc_tools)
from generated import booking_pb2, booking_pb2_grpc


def calculate_days(check_in: str, check_out: str) -> int:
    """Hitung jumlah hari antara dua tanggal."""
    d1 = datetime.fromisoformat(check_in).date()
    d2 = datetime.fromisoformat(check_out).date()
    return (d2 - d1).days


def booking_to_proto(row: dict) -> booking_pb2.Booking:
    """Convert DB row ke proto Booking message."""
    additional = [
        booking_pb2.AdditionalService(
            service_id=str(s.get("service_id", "")),
            service_name=s.get("service_name", ""),
            price=float(s.get("price", 0))
        )
        for s in (row.get("additional_services") or [])
    ]
    
    return booking_pb2.Booking(
        id=str(row.get("id", "")),
        customer_id=str(row.get("customer_id", "")),
        customer_name=row.get("customer_name", "") or "",
        customer_email=row.get("customer_email", "") or "",
        pet_id=str(row.get("pet_id", "")),
        pet_name=row.get("pet_name", "") or "",
        pet_type=row.get("pet_type", "") or "",
        room_id=str(row.get("room_id", "")),
        room_name=row.get("room_name", "") or "",
        check_in_date=str(row.get("check_in_date", "")),
        check_out_date=str(row.get("check_out_date", "")),
        total_days=int(row.get("total_days", 0)),
        price_per_day=float(row.get("price_per_day", 0)),
        additional_services=additional,
        total_price=float(row.get("total_price", 0)),
        special_notes=row.get("special_notes", "") or "",
        status=row.get("status", "pending"),
        rejection_reason=row.get("rejection_reason", "") or "",
        approved_by=str(row.get("approved_by", "") or ""),
        approved_at=str(row.get("approved_at", "") or ""),
        payment_status=row.get("payment_status", "unpaid"),
        created_at=str(row.get("created_at", "")),
        updated_at=str(row.get("updated_at", "")),
    )


class BookingServicer(booking_pb2_grpc.BookingServiceServicer):
    """Implementasi gRPC BookingService."""

    def __init__(self):
        self.db = get_supabase()

    # ==================== CUSTOMER ====================

    def CreateBooking(self, request, context):
        try:
            total_days = calculate_days(request.check_in_date, request.check_out_date)
            if total_days <= 0:
                return booking_pb2.BookingResponse(
                    success=False, message="Tanggal tidak valid"
                )

            services_list = [
                {
                    "service_id": s.service_id,
                    "service_name": s.service_name,
                    "price": s.price
                }
                for s in request.additional_services
            ]
            services_total = sum(s["price"] for s in services_list)
            total_price = (request.price_per_day * total_days) + services_total

            new_booking = {
                "customer_id": request.customer_id,
                "customer_name": request.customer_name,
                "customer_email": request.customer_email,
                "pet_id": request.pet_id,
                "pet_name": request.pet_name,
                "pet_type": request.pet_type,
                "room_id": request.room_id,
                "room_name": request.room_name,
                "check_in_date": request.check_in_date,
                "check_out_date": request.check_out_date,
                "total_days": total_days,
                "price_per_day": request.price_per_day,
                "additional_services": services_list,
                "total_price": total_price,
                "special_notes": request.special_notes,
                "status": "pending",
                "payment_status": "unpaid",
            }

            result = self.db.table("bookings").insert(new_booking).execute()

            return booking_pb2.BookingResponse(
                success=True,
                message="Booking berhasil dibuat",
                data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            context.set_code(grpc.StatusCode.INTERNAL)
            return booking_pb2.BookingResponse(success=False, message=str(e))

    def GetMyBookings(self, request, context):
        try:
            result = (
                self.db.table("bookings")
                .select("*")
                .eq("customer_id", request.customer_id)
                .order("created_at", desc=True)
                .execute()
            )
            bookings = [booking_to_proto(r) for r in result.data]
            return booking_pb2.BookingListResponse(
                success=True, message="OK", count=len(bookings), data=bookings
            )
        except Exception as e:
            return booking_pb2.BookingListResponse(success=False, message=str(e))

    def CancelBooking(self, request, context):
        try:
            existing = self.db.table("bookings").select("*").eq("id", request.id).execute()
            if not existing.data:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak ditemukan"
                )
            
            current = existing.data[0]
            if current["status"] not in ["pending", "approved"]:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak dapat dibatalkan"
                )

            result = (
                self.db.table("bookings")
                .update({"status": "cancelled"})
                .eq("id", request.id)
                .execute()
            )
            return booking_pb2.BookingResponse(
                success=True,
                message="Booking dibatalkan",
                data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            return booking_pb2.BookingResponse(success=False, message=str(e))

    # ==================== ADMIN - FITUR 4 ====================

    def GetAllBookings(self, request, context):
        try:
            query = self.db.table("bookings").select("*")
            if request.status:
                query = query.eq("status", request.status)
            if request.start_date:
                query = query.gte("created_at", request.start_date)
            if request.end_date:
                query = query.lte("created_at", request.end_date)

            result = query.order("created_at", desc=True).execute()
            bookings = [booking_to_proto(r) for r in result.data]
            return booking_pb2.BookingListResponse(
                success=True, message="OK", count=len(bookings), data=bookings
            )
        except Exception as e:
            return booking_pb2.BookingListResponse(success=False, message=str(e))

    def GetPendingBookings(self, request, context):
        try:
            result = (
                self.db.table("bookings")
                .select("*")
                .eq("status", "pending")
                .order("created_at", desc=True)
                .execute()
            )
            bookings = [booking_to_proto(r) for r in result.data]
            return booking_pb2.BookingListResponse(
                success=True, message="OK", count=len(bookings), data=bookings
            )
        except Exception as e:
            return booking_pb2.BookingListResponse(success=False, message=str(e))

    def ApproveBooking(self, request, context):
        try:
            existing = self.db.table("bookings").select("*").eq("id", request.id).execute()
            if not existing.data:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak ditemukan"
                )
            if existing.data[0]["status"] != "pending":
                return booking_pb2.BookingResponse(
                    success=False,
                    message=f"Booking sudah berstatus: {existing.data[0]['status']}"
                )

            result = (
                self.db.table("bookings")
                .update({
                    "status": "approved",
                    "approved_by": request.admin_id,
                    "approved_at": datetime.utcnow().isoformat()
                })
                .eq("id", request.id)
                .execute()
            )
            return booking_pb2.BookingResponse(
                success=True,
                message="Booking disetujui",
                data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            return booking_pb2.BookingResponse(success=False, message=str(e))

    def RejectBooking(self, request, context):
        try:
            if not request.rejection_reason:
                return booking_pb2.BookingResponse(
                    success=False, message="Alasan penolakan harus diisi"
                )

            existing = self.db.table("bookings").select("*").eq("id", request.id).execute()
            if not existing.data:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak ditemukan"
                )
            if existing.data[0]["status"] != "pending":
                return booking_pb2.BookingResponse(
                    success=False,
                    message=f"Booking sudah berstatus: {existing.data[0]['status']}"
                )

            result = (
                self.db.table("bookings")
                .update({
                    "status": "rejected",
                    "rejection_reason": request.rejection_reason,
                    "approved_by": request.admin_id,
                    "approved_at": datetime.utcnow().isoformat()
                })
                .eq("id", request.id)
                .execute()
            )
            return booking_pb2.BookingResponse(
                success=True,
                message="Booking ditolak",
                data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            return booking_pb2.BookingResponse(success=False, message=str(e))

    def UpdateBookingStatus(self, request, context):
        try:
            allowed = ["checked_in", "checked_out", "cancelled"]
            if request.status not in allowed:
                return booking_pb2.BookingResponse(
                    success=False, message="Status tidak valid"
                )

            result = (
                self.db.table("bookings")
                .update({"status": request.status})
                .eq("id", request.id)
                .execute()
            )
            if not result.data:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak ditemukan"
                )
            return booking_pb2.BookingResponse(
                success=True,
                message=f"Status diubah ke {request.status}",
                data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            return booking_pb2.BookingResponse(success=False, message=str(e))

    def GetBookingById(self, request, context):
        try:
            result = self.db.table("bookings").select("*").eq("id", request.id).execute()
            if not result.data:
                return booking_pb2.BookingResponse(
                    success=False, message="Booking tidak ditemukan"
                )
            return booking_pb2.BookingResponse(
                success=True, message="OK", data=booking_to_proto(result.data[0])
            )
        except Exception as e:
            return booking_pb2.BookingResponse(success=False, message=str(e))
