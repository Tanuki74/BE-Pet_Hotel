import grpc
from concurrent import futures
import sys
import os
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'generated')))
from generated import pet_hotel_pb2_grpc
from services.user_service import UserServiceServicer
from services.auth_service import AuthServiceServicer
from services.room_service import RoomServiceServicer
from services.booking_service import BookingServiceServicer
from services.report_service import ReportServiceServicer
from services.service_management_service import ServiceManagementServicer
from generated import service_management_pb2_grpc
from services.profile_service import ProfileServiceServicer
from generated import profile_pb2_grpc

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pet_hotel_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    pet_hotel_pb2_grpc.add_AuthServiceServicer_to_server(AuthServiceServicer(), server)
    pet_hotel_pb2_grpc.add_RoomServiceServicer_to_server(RoomServiceServicer(), server)
    pet_hotel_pb2_grpc.add_BookingServiceServicer_to_server(BookingServiceServicer(), server)
    pet_hotel_pb2_grpc.add_ReportServiceServicer_to_server(ReportServiceServicer(), server)
    service_management_pb2_grpc.add_ServiceManagementServicer_to_server(ServiceManagementServicer(), server)
    profile_pb2_grpc.add_ProfileServiceServicer_to_server(ProfileServiceServicer(), server)


    grpc_port = os.getenv("GRPC_PORT")
    server.add_insecure_port(f'[::]:{grpc_port}')
    server.start()
    print(f"gRPC Server started on port {grpc_port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()