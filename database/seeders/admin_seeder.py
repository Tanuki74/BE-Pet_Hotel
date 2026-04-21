import os
import sys
from supabase import create_client, Client
from dotenv import load_dotenv

# Menambahkan root directory ke sys.path agar bisa import app.core
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from app.core.security import hash_password

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: SUPABASE_URL atau SUPABASE_KEY tidak ditemukan di .env")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def seed_admin():
    name = "Super Admin"
    email = "admin@example.com"
    password = "password" # Ganti sesuai keinginan
    
    # Gunakan fungsi hash terpusat
    hashed_password = hash_password(password)
    
    data = {
        "name": name,
        "email": email,
        "password": hashed_password,
        "role": "admin"
    }
    
    print(f"Sedang membuat akun admin: {email}...")
    
    try:
        # Cek apakah user sudah ada
        check = supabase.table("users").select("*").eq("email", email).execute()
        if check.data:
            print(f"User dengan email {email} sudah ada.")
            return

        response = supabase.table("users").insert(data).execute()
        if response.data:
            print(f"Sukses! Akun Admin berhasil dibuat.")
            print(f"Email: {email}")
            print(f"Password: {password}")
        else:
            print("Gagal membuat akun admin.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    seed_admin()
