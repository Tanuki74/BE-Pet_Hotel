from generated import service_management_pb2, service_management_pb2_grpc
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class ServiceManagementServicer(service_management_pb2_grpc.ServiceManagementServicer):
    def CreateService(self, request, context):
        try:
            data = {
                "name": request.name,
                "description": request.description,
                "price": request.price
            }
            response = supabase.table("hotel_services").insert(data).execute()
            if response.data:
                s = response.data[0]
                return service_management_pb2.ServiceResponse(
                    success=True,
                    message="Layanan berhasil dibuat",
                    data=service_management_pb2.Service(
                        id=s["id"],
                        name=s["name"],
                        description=s.get("description", ""),
                        price=float(s["price"]),
                        created_at=s["created_at"],
                        updated_at=s["updated_at"]
                    )
                )
            return service_management_pb2.ServiceResponse(success=False, message="Gagal membuat layanan")
        except Exception as e:
            return service_management_pb2.ServiceResponse(success=False, message=str(e))

    def UpdateService(self, request, context):
        try:
            data = {
                "name": request.name,
                "description": request.description,
                "price": request.price
            }
            # Bersihkan data dari nilai None
            data = {k: v for k, v in data.items() if v is not None}
            
            response = supabase.table("hotel_services").update(data).eq("id", request.id).execute()
            if response.data:
                s = response.data[0]
                return service_management_pb2.ServiceResponse(
                    success=True,
                    message="Layanan berhasil diperbarui",
                    data=service_management_pb2.Service(
                        id=s["id"],
                        name=s["name"],
                        description=s.get("description", ""),
                        price=float(s["price"]),
                        created_at=s["created_at"],
                        updated_at=s["updated_at"]
                    )
                )
            return service_management_pb2.ServiceResponse(success=False, message="Layanan tidak ditemukan")
        except Exception as e:
            return service_management_pb2.ServiceResponse(success=False, message=str(e))

    def DeleteService(self, request, context):
        try:
            response = supabase.table("hotel_services").delete().eq("id", request.id).execute()
            if response.data:
                return service_management_pb2.ServiceResponse(success=True, message="Layanan berhasil dihapus")
            return service_management_pb2.ServiceResponse(success=False, message="Layanan tidak ditemukan")
        except Exception as e:
            return service_management_pb2.ServiceResponse(success=False, message=str(e))

    def ListServices(self, request, context):
        try:
            response = supabase.table("hotel_services").select("*").execute()
            services = [
                service_management_pb2.Service(
                    id=s["id"],
                    name=s["name"],
                    description=s.get("description", ""),
                    price=float(s["price"]),
                    created_at=s["created_at"],
                    updated_at=s["updated_at"]
                )
                for s in response.data
            ]
            return service_management_pb2.ServiceListResponse(
                success=True,
                message="Daftar layanan berhasil diambil",
                data=services
            )
        except Exception as e:
            return service_management_pb2.ServiceListResponse(success=False, message=str(e))

    def GetServiceById(self, request, context):
        try:
            response = supabase.table("hotel_services").select("*").eq("id", request.id).execute()
            if response.data:
                s = response.data[0]
                return service_management_pb2.ServiceResponse(
                    success=True,
                    message="Layanan ditemukan",
                    data=service_management_pb2.Service(
                        id=s["id"],
                        name=s["name"],
                        description=s.get("description", ""),
                        price=float(s["price"]),
                        created_at=s["created_at"],
                        updated_at=s["updated_at"]
                    )
                )
            return service_management_pb2.ServiceResponse(success=False, message="Layanan tidak ditemukan")
        except Exception as e:
            return service_management_pb2.ServiceResponse(success=False, message=str(e))
