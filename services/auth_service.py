from generated import pet_hotel_pb2, pet_hotel_pb2_grpc
from supabase import create_client, Client
from app.core.security import verify_password, hash_password, create_access_token, JWT_SECRET, JWT_ALGORITHM
from jose import JWTError, jwt
from datetime import datetime, timedelta
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class AuthServiceServicer(pet_hotel_pb2_grpc.AuthServiceServicer):
    def Login(self, request, context):
        try:
            response = supabase.table("users").select("*").eq("email", request.email).execute()
            if not response.data:
                return pet_hotel_pb2.LoginResponse(success=False, message="Invalid credentials")

            user = response.data[0]
            if not verify_password(request.password, user.get("password", "")):
                return pet_hotel_pb2.LoginResponse(success=False, message="Invalid credentials")

            access_token = create_access_token({
                "sub": user["id"],
                "role": user.get("role", "customer"),
                "email": user["email"]
            })
            refresh_token = create_access_token({
                "sub": user["id"],
                "type": "refresh"
            })

            return pet_hotel_pb2.LoginResponse(
                success=True,
                message="Login successful",
                access_token=access_token,
                refresh_token=refresh_token,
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
        except Exception as e:
            return pet_hotel_pb2.LoginResponse(success=False, message=str(e))

    def Register(self, request, context):
        try:
            hashed_password = hash_password(request.password)
            data = {
                "name": request.name,
                "email": request.email,
                "password": hashed_password,
                "role": request.role if request.role in ["admin", "customer"] else "customer",
                "image": request.image or ""
            }
            print(f"DEBUG REGISTER DATA: {data}")
            response = supabase.table("users").insert(data).execute()
            if response.data:
                user = response.data[0]
                return pet_hotel_pb2.RegisterResponse(
                    success=True,
                    message="User registered",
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
            return pet_hotel_pb2.RegisterResponse(success=False, message="Registration failed")
        except Exception as e:
            print(f"DEBUG ERROR REGISTRATION: {e}")
            return pet_hotel_pb2.RegisterResponse(success=False, message=str(e))

    def ValidateToken(self, request, context):
        try:
            payload = jwt.decode(request.token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
            user_id = payload.get("sub")
            if user_id is None:
                return pet_hotel_pb2.ValidateTokenResponse(success=False, is_valid=False)
            return pet_hotel_pb2.ValidateTokenResponse(success=True, user_id=user_id, is_valid=True)
        except JWTError:
            return pet_hotel_pb2.ValidateTokenResponse(success=False, is_valid=False)

    def RefreshToken(self, request, context):
        try:
            payload = jwt.decode(request.refresh_token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
            user_id = payload.get("sub")
            if user_id is None:
                return pet_hotel_pb2.RefreshTokenResponse(success=False, message="Invalid refresh token")

            # Fetch user to get current role
            user_response = supabase.table("users").select("role", "email").eq("id", user_id).execute()
            user_data = user_response.data[0] if user_response.data else {}
            
            new_access_token = create_access_token({
                "sub": user_id,
                "role": user_data.get("role", "customer"),
                "email": user_data.get("email", "")
            })
            new_refresh_token = create_access_token({
                "sub": user_id, 
                "type": "refresh"
            })

            return pet_hotel_pb2.RefreshTokenResponse(
                success=True,
                message="Token refreshed",
                access_token=new_access_token,
                refresh_token=new_refresh_token
            )
        except JWTError:
            return pet_hotel_pb2.RefreshTokenResponse(success=False, message="Invalid refresh token")
