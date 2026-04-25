from generated import profile_pb2, profile_pb2_grpc
from supabase import create_client, Client
import os

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class ProfileServiceServicer(profile_pb2_grpc.ProfileServiceServicer):
    def GetProfile(self, request, context):
        try:
            response = supabase.table("users").select("id, name, email, phone, address, image").eq("id", request.id).execute()
            if not response.data:
                context.set_details("Profile not found")
                context.set_code(5) # NOT_FOUND
                return profile_pb2.ProfileResponse()

            user_data = response.data[0]
            profile = profile_pb2.Profile(
                id=str(user_data.get("id", "")),
                name=user_data.get("name", ""),
                email=user_data.get("email", ""),
                phone=user_data.get("phone", "") or "",
                address=user_data.get("address", "") or "",
                image=user_data.get("image", "") or ""
            )
            return profile_pb2.ProfileResponse(profile=profile)
        except Exception as e:
            context.set_details(str(e))
            context.set_code(13) # INTERNAL
            return profile_pb2.ProfileResponse()

    def UpdateProfile(self, request, context):
        try:
            data = {
                "name": request.name,
                "phone": request.phone,
                "address": request.address,
                "image": request.image
            }
            response = supabase.table("users").update(data).eq("id", request.id).execute()
            
            if not response.data:
                context.set_details("Profile not found or update failed")
                context.set_code(5) # NOT_FOUND
                return profile_pb2.ProfileResponse()
                
            user_data = response.data[0]
            profile = profile_pb2.Profile(
                id=str(user_data.get("id", "")),
                name=user_data.get("name", ""),
                email=user_data.get("email", ""),
                phone=user_data.get("phone", "") or "",
                address=user_data.get("address", "") or "",
                image=user_data.get("image", "") or ""
            )
            return profile_pb2.ProfileResponse(profile=profile)
        except Exception as e:
            context.set_details(str(e))
            context.set_code(13) # INTERNAL
            return profile_pb2.ProfileResponse()
