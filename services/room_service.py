from generated import pet_hotel_pb2, pet_hotel_pb2_grpc
from supabase import create_client, Client
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class RoomServiceServicer(pet_hotel_pb2_grpc.RoomServiceServicer):
    def GetRoom(self, request, context):
        try:
            response = supabase.table("rooms").select("*").eq("id", request.id).execute()
            if response.data:
                room = response.data[0]
                return pet_hotel_pb2.GetRoomResponse(
                    success=True,
                    message="Room found",
                    room=pet_hotel_pb2.Room(
                        id=room["id"],
                        room_number=room["room_number"],
                        type=room["type"],
                        price=float(room["price"]),
                        status=room["status"],
                        description=room.get("description", ""),
                        image=room.get("image", ""),
                        created_at=room["created_at"],
                        updated_at=room["updated_at"]
                    )
                )
            return pet_hotel_pb2.GetRoomResponse(success=False, message="Room not found")
        except Exception as e:
            return pet_hotel_pb2.GetRoomResponse(success=False, message=str(e))

    def CreateRoom(self, request, context):
        try:
            data = {
                "room_number": request.room_number,
                "type": request.type,
                "price": request.price,
                "status": request.status or "available",
                "description": request.description or "",
                "image": request.image or ""
            }
            response = supabase.table("rooms").insert(data).execute()
            if response.data:
                room = response.data[0]
                return pet_hotel_pb2.GetRoomResponse(
                    success=True,
                    message="Room created",
                    room=pet_hotel_pb2.Room(
                        id=room["id"],
                        room_number=room["room_number"],
                        type=room["type"],
                        price=float(room["price"]),
                        status=room["status"],
                        description=room.get("description", ""),
                        image=room.get("image", ""),
                        created_at=room["created_at"],
                        updated_at=room["updated_at"]
                    )
                )
            return pet_hotel_pb2.GetRoomResponse(success=False, message="Failed to create room")
        except Exception as e:
            return pet_hotel_pb2.GetRoomResponse(success=False, message=str(e))

    def ListRooms(self, request, context):
        try:
            offset = (request.page - 1) * request.limit
            response = supabase.table("rooms").select("*", count="exact").range(offset, offset + request.limit - 1).execute()
            rooms = [
                pet_hotel_pb2.Room(
                    id=r["id"],
                    room_number=r["room_number"],
                    type=r["type"],
                    price=float(r["price"]),
                    status=r["status"],
                    description=r.get("description", ""),
                    image=r.get("image", ""),
                    created_at=r["created_at"],
                    updated_at=r["updated_at"]
                )
                for r in response.data
            ]
            return pet_hotel_pb2.ListRoomsResponse(
                success=True,
                rooms=rooms,
                total=response.count if response.count is not None else len(rooms),
                page=request.page,
                limit=request.limit
            )
        except Exception as e:
            return pet_hotel_pb2.ListRoomsResponse(success=False, message=str(e))

    def UpdateRoom(self, request, context):
        try:
            data = {
                "room_number": request.room_number,
                "type": request.type,
                "price": request.price,
                "status": request.status,
                "description": request.description,
                "image": request.image
            }
            # Filter out keys with empty values if necessary, or keep them
            data = {k: v for k, v in data.items() if v is not None}
            
            response = supabase.table("rooms").update(data).eq("id", request.id).execute()
            if response.data:
                room = response.data[0]
                return pet_hotel_pb2.GetRoomResponse(
                    success=True,
                    message="Room updated",
                    room=pet_hotel_pb2.Room(
                        id=room["id"],
                        room_number=room["room_number"],
                        type=room["type"],
                        price=float(room["price"]),
                        status=room["status"],
                        description=room.get("description", ""),
                        image=room.get("image", ""),
                        created_at=room["created_at"],
                        updated_at=room["updated_at"]
                    )
                )
            return pet_hotel_pb2.GetRoomResponse(success=False, message="Room not found")
        except Exception as e:
            return pet_hotel_pb2.GetRoomResponse(success=False, message=str(e))

    def DeleteRoom(self, request, context):
        try:
            supabase.table("rooms").delete().eq("id", request.id).execute()
            return pet_hotel_pb2.DeleteRoomResponse(success=True, message="Room deleted")
        except Exception as e:
            return pet_hotel_pb2.DeleteRoomResponse(success=False, message=str(e))
