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

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pet_hotel_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    pet_hotel_pb2_grpc.add_AuthServiceServicer_to_server(AuthServiceServicer(), server)
    pet_hotel_pb2_grpc.add_RoomServiceServicer_to_server(RoomServiceServicer(), server)


    grpc_port = os.getenv("GRPC_PORT")
    server.add_insecure_port(f'[::]:{grpc_port}')
    server.start()
    print(f"gRPC Server started on port {grpc_port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()