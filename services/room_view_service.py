"""
gRPC implementation untuk RoomViewService.
Fitur 3 Customer: Lihat Daftar Kamar Tersedia
NOTE: Ini READ-ONLY. Tabel 'rooms' dikelola oleh Banny.
"""
import grpc
from database.supabase_client import get_supabase

from generated import room_view_pb2, room_view_pb2_grpc


def room_to_proto(row: dict) -> room_view_pb2.Room:
    return room_view_pb2.Room(
        id=str(row.get("id", "")),
        name=row.get("name", "") or "",
        description=row.get("description", "") or "",
        capacity=int(row.get("capacity", 0)),
        price_per_day=float(row.get("price_per_day", 0)),
        pet_type=row.get("pet_type", "") or "",
        facilities=row.get("facilities", []) or [],
        photos=row.get("photos", []) or [],
        is_available=bool(row.get("is_available", False)),
        status=row.get("status", "active"),
        created_at=str(row.get("created_at", "")),
    )


class RoomViewServicer(room_view_pb2_grpc.RoomViewServiceServicer):
    """Read-only room viewer for customer."""

    def __init__(self):
        self.db = get_supabase()

    def GetAvailableRooms(self, request, context):
        try:
            query = (
                self.db.table("rooms")
                .select("*")
                .eq("is_available", True)
                .eq("status", "active")
            )

            # Filter pet type (include 'all' as match)
            if request.pet_type:
                query = query.in_("pet_type", [request.pet_type, "all"])

            if request.min_price > 0:
                query = query.gte("price_per_day", request.min_price)
            if request.max_price > 0:
                query = query.lte("price_per_day", request.max_price)

            # Sorting
            if request.sort_by == "price_asc":
                query = query.order("price_per_day", desc=False)
            elif request.sort_by == "price_desc":
                query = query.order("price_per_day", desc=True)
            else:
                query = query.order("created_at", desc=True)

            result = query.execute()
            rooms = [room_to_proto(r) for r in result.data]

            return room_view_pb2.RoomListResponse(
                success=True, message="OK", count=len(rooms), data=rooms
            )
        except Exception as e:
            return room_view_pb2.RoomListResponse(success=False, message=str(e))

    def GetRoomById(self, request, context):
        try:
            result = self.db.table("rooms").select("*").eq("id", request.id).execute()
            if not result.data:
                return room_view_pb2.RoomResponse(
                    success=False, message="Kamar tidak ditemukan"
                )
            return room_view_pb2.RoomResponse(
                success=True, message="OK", data=room_to_proto(result.data[0])
            )
        except Exception as e:
            return room_view_pb2.RoomResponse(success=False, message=str(e))
