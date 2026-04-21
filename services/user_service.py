from generated import pet_hotel_pb2, pet_hotel_pb2_grpc
from supabase import create_client, Client
from app.core.security import hash_password
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class UserServiceServicer(pet_hotel_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        try:
            response = supabase.table("users").select("*").eq("id", request.id).execute()
            if response.data:
                user = response.data[0]
                return pet_hotel_pb2.GetUserResponse(
                    success=True,
                    message="User found",
                    user=pet_hotel_pb2.User(
                        id=user["id"],
                        name=user["name"],
                        email=user["email"],
                        role=user.get("role", ""),
                        email_verified_at=user.get("email_verified_at", ""),
                        image=user.get("image", ""),
                        created_at=user["created_at"],
                        updated_at=user["updated_at"]
                    )
                )
            return pet_hotel_pb2.GetUserResponse(success=False, message="User not found")
        except Exception as e:
            return pet_hotel_pb2.GetUserResponse(success=False, message=str(e))

    def CreateUser(self, request, context):
        try:
            hashed_password = hash_password(request.password)
            data = {
                "name": request.name,
                "email": request.email,
                "password": hashed_password,
                "role": request.role if request.role in ["admin", "customer"] else "customer",
                "image": request.image or ""
            }
            response = supabase.table("users").insert(data).execute()
            if response.data:
                user = response.data[0]
                return pet_hotel_pb2.CreateUserResponse(
                    success=True,
                    message="User created",
                    user=pet_hotel_pb2.User(
                        id=user["id"],
                        name=user["name"],
                        email=user["email"],
                        role=user.get("role", ""),
                        email_verified_at=user.get("email_verified_at", ""),
                        image=user.get("image", ""),
                        created_at=user["created_at"],
                        updated_at=user["updated_at"]
                    )
                )
            return pet_hotel_pb2.CreateUserResponse(success=False, message="Failed to create user")
        except Exception as e:
            return pet_hotel_pb2.CreateUserResponse(success=False, message=str(e))

    def ListUsers(self, request, context):
        try:
            offset = (request.page - 1) * request.limit
            response = supabase.table("users").select("*").range(offset, offset + request.limit - 1).execute()
            users = [
                pet_hotel_pb2.User(
                    id=u["id"],
                    name=u["name"],
                    email=u["email"],
                    role=u.get("role", ""),
                    email_verified_at=u.get("email_verified_at", ""),
                    image=u.get("image", ""),
                    created_at=u["created_at"],
                    updated_at=u["updated_at"]
                )
                for u in response.data
            ]
            return pet_hotel_pb2.ListUsersResponse(
                  success=True,
                users=users,
                total=len(response.data),
                page=request.page,
                limit=request.limit
            )
        except Exception as e:
            return pet_hotel_pb2.ListUsersResponse(success=False, message=str(e))

    def UpdateUser(self, request, context):
        try:
            data = {
                "name": request.name, 
                "email": request.email,
                "role": request.role,
                "image": request.image
            }
            # Filter out empty strings if we don't want to overwrite with empty
            data = {k: v for k, v in data.items() if v}
            response = supabase.table("users").update(data).eq("id", request.id).execute()
            if response.data:
                user = response.data[0]
                return pet_hotel_pb2.UpdateUserResponse(
                    success=True,
                    message="User updated",
                    user=pet_hotel_pb2.User(
                        id=user["id"],
                        name=user["name"],
                        email=user["email"],
                        role=user.get("role", ""),
                        email_verified_at=user.get("email_verified_at", ""),
                        image=user.get("image", ""),
                        created_at=user["created_at"],
                        updated_at=user["updated_at"]
                    )
                )
            return pet_hotel_pb2.UpdateUserResponse(success=False, message="User not found")
        except Exception as e:
            return pet_hotel_pb2.UpdateUserResponse(success=False, message=str(e))

    def DeleteUser(self, request, context):
        try:
            supabase.table("users").delete().eq("id", request.id).execute()
            return pet_hotel_pb2.DeleteUserResponse(success=True, message="User deleted")
        except Exception as e:
            return pet_hotel_pb2.DeleteUserResponse(success=False, message=str(e))
