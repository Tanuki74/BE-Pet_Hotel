# IAETubes Backend (Pet Hotel)

gRPC Backend dengan FastAPI sebagai API Gateway dan Supabase sebagai database.

## Struktur Folder

```text
be-pet-hotel/
├── app/                        # Logika Utama Aplikasi (Core, Hashing, JWT)
├── proto/                      # Definisi Proto files (.proto)
├── generated/                  # Auto-generated Python code dari Proto
├── services/                   # Implementasi Business Logic (gRPC Servicer)
├── routers/                    # Endpoint REST (FastAPI)
├── supabase/                   # Database Migrations & Config
├── grpc_server.py              # Entry point gRPC server (Port 50051)
├── main.py                     # Entry point FastAPI gateway (Port 8000)
└── .env                        # Environment variables
```

---

## 🛠 Instalasi & Setup

### 1. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Konfigurasi Environment
Salin `.env.example` menjadi `.env` dan isi kredensial Supabase serta port yang diperlukan.

---

## 🚀 Workflow: Menambah Fitur Baru (End-to-End)

Ikuti langkah-langkah ini untuk menambah endpoint baru ke dalam proyek:

### Langkah 1: Database Migration (Jika butuh tabel baru)
Buat migrasi baru untuk membuat tabel di Supabase:
```bash
npx supabase migration new create_example_table
# Isi file SQL di folder supabase/migrations/
npx supabase db push
```

### Langkah 2: Definisikan Proto
Buat atau update file di folder `proto/` (misal: `example.proto`). Tentukan `service` dan `message` yang dibutuhkan.

### Langkah 3: Generate Python Code
Gunakan perintah ini untuk men-generate ulang semua file proto:
```bash
python -m grpc_tools.protoc -I./proto --python_out=./generated --grpc_python_out=./generated ./proto/*.proto
```

### Langkah 4: Implementasi Service (gRPC)
Buat file baru di `services/example_service.py`. Implementasikan logika bisnis dengan mewarisi kelas dari folder `generated`.

### Langkah 5: Registrasi Service di gRPC Server
Buka `grpc_server.py`, import service baru kamu, dan tambahkan ke server:
```python
# grpc_server.py
from services.example_service import ExampleServiceServicer
...
example_pb2_grpc.add_ExampleServiceServicer_to_server(ExampleServiceServicer(), server)
```

### Langkah 6: Buat Router FastAPI
Buat file di `routers/example_router.py`. Buat endpoint REST yang memanggil gRPC service tersebut menggunakan gRPC stub.

### Langkah 7: Registrasi Router di Main App
Buka `main.py` dan daftarkan router baru:
```python
# main.py
from routers.example_router import router as example_router
...
app.include_router(example_router)
```

---

## 🖥 Menjalankan Proyek

Pastikan gRPC server berjalan sebelum menjalankan FastAPI gateway.

1.  **Terminal 1 (gRPC Server):**
    ```bash
    python grpc_server.py
    ```
2.  **Terminal 2 (FastAPI Gateway):**
    ```bash
    uvicorn main:app --reload --port 8000
    ```

**Dokumentasi API:** Buka [http://localhost:8000/docs](http://localhost:8000/docs) setelah server berjalan.

---

## 📝 Best Practices
- **Proto Naming**: Gunakan `PascalCase` untuk Message dan `snake_case` untuk field.
- **Migration**: Jangan mengubah file migrasi yang sudah di-push (Remote). Gunakan `migration new` untuk perubahan baru.
- **Generated Files**: Jangan mengedit file di folder `generated/` secara manual.
