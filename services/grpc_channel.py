import grpc
import os
from generated import pet_hotel_pb2_grpc, service_management_pb2_grpc

def get_grpc_channel():
    host = os.getenv("GRPC_HOST")
    port = os.getenv("GRPC_PORT")
    return grpc.insecure_channel(f'{host}:{port}')

def get_user_stub():
    return pet_hotel_pb2_grpc.UserServiceStub(get_grpc_channel())

def get_auth_stub():
    return pet_hotel_pb2_grpc.AuthServiceStub(get_grpc_channel())

def get_room_stub():
    return pet_hotel_pb2_grpc.RoomServiceStub(get_grpc_channel())

def get_service_management_stub():
    return service_management_pb2_grpc.ServiceManagementStub(get_grpc_channel())