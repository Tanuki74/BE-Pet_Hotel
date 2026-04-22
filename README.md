# IAETubes Backend (Pet Hotel)

gRPC Backend dengan FastAPI sebagai API Gateway dan Supabase sebagai database.

## Struktur Folder

```text
be-pet-hotel/
├── app/                        # Logika Utama Aplikasi (Core, Hashing, JWT)
├── proto/                      # Definisi Proto files
├── generated/                  # Generated Python code dari Proto
├── services/                   # Implementasi Service gRPC
├── routers/                    # Endpoint REST FastAPI
├── supabase/
│   └── migrations/             # SQL Migrations (Gunakan Supabase CLI)
├── database/                   # Database helpers
│   └── seeders/                # Script Seeder (Admin, dll)
├── grpc_server.py              # Entry point gRPC server
├── main.py                     # Entry point FastAPI gateway
└── .env
```

## Instalasi & Setup

### 1. Setup Virtual Environment & Deps
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Konfigurasi Environment (`.env`)
Salin file `.env.example` menjadi `.env` dan isi dengan kredensial Supabase kamu.

---

## Manajemen Database (Supabase CLI)

Kami merekomendasikan penggunaan **Supabase CLI** agar sinkronisasi database lebih otomatis dan teracak di Git (Migration-based).

### A. Setup Awal (Hanya Sekali)
1. Install CLI: `npm install supabase --save-dev`
2. Login: `npx supabase login`
3. Link Project: `npx supabase link --project-ref <id-proyek-kamu>`

### B. Cara Update Database (Migration)
Jika kamu atau developer lain ingin menambah tabel atau mengubah kolom:
1. Buat file SQL baru di folder `supabase/migrations/`.
   Format nama: `YYYYMMDDHHMMSS_nama_perubahan.sql` 
   (Contoh: `20260421100000_create_bookings.sql`)
2. Jalankan perintah sinkronisasi:
   ```bash
   npx supabase db push
   ```
   *Perintah ini akan mendeteksi file SQL baru dan menjalankannya ke database Supabase kamu.*

---

## Menjalankan Server

### 1. Generate Proto Code (Jika ada perubahan .proto)
```bash
python -m grpc_tools.protoc -I./proto --python_out=./generated --pyi_out=./generated --grpc_python_out=./generated ./proto/pet-hotel.proto ./proto/booking.proto ./proto/report.proto ./proto/room_view.proto
```

Jika muncul error import seperti `No module named 'booking_pb2'`, ubah import di file `generated/*_pb2_grpc.py` dari `import xxx_pb2` menjadi `from generated import xxx_pb2`.

### 2. Jalankan Seeder Admin
```bash
python database/seeders/admin_seeder.py
```

### 3. Jalankan Server
- **Terminal 1 (gRPC):** `python grpc_server.py`
- **Terminal 2 (API Gateway):** `uvicorn main:app --reload --port 8000`

## API Documentation
Akses Swagger UI di: `http://localhost:8000/docs`

## License
ISC
