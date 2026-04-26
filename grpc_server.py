import grpc
from concurrent import futures
import sys
import os
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'generated')))

from generated import pet_hotel_pb2_grpc
from generated import booking_pb2_grpc
from generated import report_pb2_grpc
from generated import room_view_pb2_grpc
from generated import service_management_pb2_grpc
from generated import profile_pb2_grpc

from services.user_service import UserServiceServicer
from services.auth_service import AuthServiceServicer
from services.room_service import RoomServiceServicer
from services.booking_service import BookingServicer
from services.report_service import ReportServicer
from services.room_view_service import RoomViewServicer
from services.service_management_service import ServiceManagementServicer
from services.profile_service import ProfileServiceServicer

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    pet_hotel_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    pet_hotel_pb2_grpc.add_AuthServiceServicer_to_server(AuthServiceServicer(), server)
    pet_hotel_pb2_grpc.add_RoomServiceServicer_to_server(RoomServiceServicer(), server)
    booking_pb2_grpc.add_BookingServiceServicer_to_server(BookingServicer(), server)
    report_pb2_grpc.add_ReportServiceServicer_to_server(ReportServicer(), server)
    room_view_pb2_grpc.add_RoomViewServiceServicer_to_server(RoomViewServicer(), server)
    service_management_pb2_grpc.add_ServiceManagementServicer_to_server(ServiceManagementServicer(), server)
    profile_pb2_grpc.add_ProfileServiceServicer_to_server(ProfileServiceServicer(), server)

    grpc_port = os.getenv("GRPC_PORT", "50051")
    server.add_insecure_port(f'[::]:{grpc_port}')
    server.start()
    print(f"gRPC Server started on port {grpc_port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
