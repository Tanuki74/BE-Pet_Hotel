# IAETubes Backend

gRPC Backend dengan FastAPI sebagai API Gateway dan Supabase sebagai database.

## Arsitektur

```
Vue.js (Frontend)
    │
    │ REST HTTP
    ▼
FastAPI Gateway (port 8000)
    │
    │ gRPC
    ▼
gRPC Server (port 50051)
    │
    │ Supabase Client
    ▼
Supabase Database
```

## Struktur Folder

```
be-pet-hotel/
├── app/                        # Logika Utama Aplikasi
│   └── core/                   # Shared Security (Hashing, JWT)
├── proto/                      # Definisi Proto files
├── generated/                  # Generated Python code dari Proto
├── services/                   # Implementasi Service gRPC
├── routers/                    # Endpoint REST FastAPI
├── database/                   # Database files
│   ├── sql/                    # Migration-style SQL scripts
│   └── seeders/                # Script Seeder (Admin, dll)
├── grpc_server.py              # Entry point gRPC server
├── main.py                     # Entry point FastAPI gateway
├── requirements.txt
└── .env
```

## Instalasi

### 1. Setup Virtual Environment

```bash
cd be-pet-hotel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate Proto Code

```bash
python -m grpc_tools.protoc \
  -I./proto \
  --python_out=./generated \
  --grpc_python_out=./generated \
  ./proto/pet-hotel.proto
```

### 4. Setup Environment Variables

Buat file `.env` di root folder:

```env
# Server Config
APP_HOST=0.0.0.0
APP_PORT=8000
FRONTEND_URL=http://localhost:5173

# gRPC Config
GRPC_HOST=localhost
GRPC_PORT=50051

# Supabase Config
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
JWT_SECRET=your-super-secret-jwt-key
```

### 5. Setup Database Supabase

Untuk menyusun tabel di Supabase, ikuti langkah ini:

1. Buka [Supabase Dashboard](https://supabase.com/dashboard) dan pilih proyek kamu.
2. Klik ikon **SQL Editor** pada bilah sisi kiri (ikon `>_`).
3. Klik **+ New query**.
4. Buka file di folder `database/sql/` (mulai dari `0001_initial_schema.sql`).
5. **Copy (Salin)** seluruh isi teks di dalam file tersebut.
6. **Paste (Tempel)** ke dalam editor query Supabase.
7. Klik tombol **Run** di pojok kanan bawah.
8. Ulangi untuk file SQL dengan nomor urut berikutnya jika ada.

### 6. Jalankan Seeder Admin

Untuk membuat akun admin pertama kali:

```bash
python database/seeders/admin_seeder.py
```

## Development: Menambah Database Baru

Jika ingin menambah tabel atau mengubah kolom, **jangan mengubah file SQL yang sudah ada**. Ikuti langkah ini:

1. Buat file SQL baru di `database/sql/` dengan nomor urut berikutnya.
   Contoh: `0002_create_bookings_table.sql`
2. Tulis perintah SQL kamu di sana.
3. Jalankan file tersebut di Supabase SQL Editor.

## Menjalankan Server

### Terminal 1 — gRPC Server
```bash
python grpc_server.py
```

### Terminal 2 — FastAPI Gateway
```bash
uvicorn main:app --reload --port 8000
```

## API Examples

### Register Account
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name": "User Baru", "email": "user@example.com", "password": "password123", "role": "customer"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "password"}'
```

## License
ISC
