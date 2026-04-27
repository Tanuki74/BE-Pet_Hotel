"""
gRPC implementation untuk RoomViewService.
Fitur 3 Customer: Lihat Daftar Kamar Tersedia
NOTE: Ini READ-ONLY. Tabel 'rooms' dikelola oleh Banny.

DB columns: id, room_number, type, price, status, description, image, created_at, updated_at
Proto fields: id, name, description, capacity, price_per_day, pet_type, facilities, photos, is_available, status, created_at
"""
import grpc
from database.supabase_client import get_supabase

from generated import room_view_pb2, room_view_pb2_grpc


def room_to_proto(row: dict) -> room_view_pb2.Room:
    """Map actual DB row to proto Room message."""
    return room_view_pb2.Room(
        id=str(row.get("id", "")),
        name=row.get("room_number", "") or "",           # DB: room_number -> Proto: name
        description=row.get("description", "") or "",
        capacity=0,                                       # Not in DB, default 0
        price_per_day=float(row.get("price", 0)),         # DB: price -> Proto: price_per_day
        pet_type=row.get("type", "") or "",               # DB: type -> Proto: pet_type
        facilities=[],                                    # Not in DB
        photos=[row["image"]] if row.get("image") else [],# DB: image (single) -> Proto: photos (list)
        is_available=(row.get("status", "") == "available"),# Derive from status
        status=row.get("status", "available"),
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
                .eq("status", "available")              # Use actual DB column
            )

            # Filter pet type using 'type' column
            if request.pet_type:
                query = query.in_("type", [request.pet_type, "all"])

            # Price filtering uses 'price' column
            if request.min_price > 0:
                query = query.gte("price", request.min_price)
            if request.max_price > 0:
                query = query.lte("price", request.max_price)

            # Sorting uses 'price' column
            if request.sort_by == "price_asc":
                query = query.order("price", desc=False)
            elif request.sort_by == "price_desc":
                query = query.order("price", desc=True)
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
