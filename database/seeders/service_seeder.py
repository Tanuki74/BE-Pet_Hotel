import os
import sys
from supabase import create_client, Client
from dotenv import load_dotenv

# Menambahkan root directory ke sys.path agar bisa import
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: SUPABASE_URL atau SUPABASE_KEY tidak ditemukan di .env")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def seed_services():
    services = [
        {
            "name": "Grooming Premium",
            "description": "Mandi, potong kuku, dan pembersihan telinga.",
            "price": 150000
        },
        {
            "name": "Vaksin Tahunan",
            "description": "Vaksinasi lengkap untuk kesehatan anjing/kucing.",
            "price": 250000
        },
        {
            "name": "Pemberian Vitamin",
            "description": "Suplemen tambahan untuk daya tahan tubuh.",
            "price": 50000
        }
    ]
    
    print("Sedang mengisi data layanan tambahan...")
    
    try:
        for service in services:
            check = supabase.table("hotel_services").select("*").eq("name", service["name"]).execute()
            if check.data:
                print(f"Layanan '{service['name']}' sudah ada, melewati...")
                continue

            response = supabase.table("hotel_services").insert(service).execute()
            if response.data:
                print(f"Sukses! Layanan '{service['name']}' berhasil ditambahkan.")
            else:
                print(f"Gagal menambahkan layanan '{service['name']}'.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    seed_services()
