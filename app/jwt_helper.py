import os
from jose import jwt, JWTError
from app.core.security import JWT_SECRET, JWT_ALGORITHM

def verify_token(token: str) -> dict:
    """
    Memverifikasi JWT token dan mengembalikan payload jika valid.
    Mendukung custom JWT (HS256) dan Supabase JWT (ECC/HS256).
    """
    if token.startswith("Bearer "):
        token = token.split(" ")[1]

    # Coba verifikasi sebagai custom JWT dulu
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError:
        pass

    # Fallback: verifikasi sebagai Supabase JWT
    try:
        from database.supabase_client import get_supabase
        db = get_supabase()
        response = db.auth.get_user(token)
        if not response or not response.user:
            raise Exception("Token Supabase tidak valid")

        user = response.user
        user_id = str(user.id)

        # Ambil role dari tabel users (bukan dari Supabase auth metadata)
        db_result = db.table("users").select("role, name").eq("id", user_id).execute()
        if db_result.data:
            role = db_result.data[0].get("role", "customer")
            name = db_result.data[0].get("name", "")
        else:
            # Coba cari berdasarkan email
            email_result = db.table("users").select("role, name").eq("email", user.email).execute()
            if email_result.data:
                role = email_result.data[0].get("role", "customer")
                name = email_result.data[0].get("name", "")
            else:
                role = user.user_metadata.get("role", "customer") if user.user_metadata else "customer"
                name = user.user_metadata.get("name", "") if user.user_metadata else ""

        return {
            "sub": user_id,
            "email": user.email,
            "role": role,
            "name": name,
        }
    except Exception as e:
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
