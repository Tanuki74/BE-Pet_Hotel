import os
from jose import jwt, JWTError
from app.core.security import JWT_SECRET, JWT_ALGORITHM

def verify_token(token: str) -> dict:
    """
    Memverifikasi JWT token dan mengembalikan payload jika valid.
    Mendukung format 'Bearer <token>'.
    """
    if token.startswith("Bearer "):
        token = token.split(" ")[1]
    
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError as e:
        raise Exception(f"Invalid token: {str(e)}")

def is_admin(user: dict) -> bool:
    """
    Mengecek apakah user memiliki role admin dari payload token.
    """
    return user.get("role") == "admin"

def get_user_id(user: dict) -> str:
    """
    Mengambil ID user (sub) dari payload token.
    """
    return user.get("sub")
