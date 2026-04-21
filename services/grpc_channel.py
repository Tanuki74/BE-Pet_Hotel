import grpc
from generated import pet_hotel_pb2_grpc

def get_grpc_channel():
    return grpc.insecure_channel('localhost:50051')

def get_user_stub():
    return pet_hotel_pb2_grpc.UserServiceStub(get_grpc_channel())

def get_auth_stub():
    return pet_hotel_pb2_grpc.AuthServiceStub(get_grpc_channel())