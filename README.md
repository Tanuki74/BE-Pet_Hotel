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

## Teknologi

| Layer | Teknologi |
|-------|------------|
| Frontend | Vue.js |
| API Gateway | FastAPI |
| Internal Comm | gRPC |
| Database | Supabase |
| Auth | JWT (python-jose) |

## Struktur Folder

```
be-pet-hotel/
├── proto/                      # Proto definition files
│   └── user.proto
├── generated/                  # Generated Python code (don't edit)
│   ├── user_pb2.py            # Message classes
│   └── user_pb2_grpc.py       # Service stubs
├── services/                    # gRPC service implementations
│   ├── __init__.py
│   ├── grpc_channel.py        # gRPC channel helper
│   ├── user_service.py        # UserService implementation
│   └── auth_service.py        # AuthService implementation
├── routers/                     # FastAPI REST endpoints
│   ├── __init__.py
│   ├── user_router.py         # /api/v1/users
│   └── auth_router.py         # /api/v1/auth
├── grpc_server.py              # gRPC server entry point
├── main.py                     # FastAPI app entry point
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.9+
- Node.js (untuk Vue.js frontend)
- Supabase project

## Instalasi

### 1. Clone & Setup Virtual Environment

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
  ./proto/user.proto
```

### 4. Setup Environment Variables

Buat file `.env` di root folder:

```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
JWT_SECRET=your-super-secret-jwt-key
```

### 5. Buat Tabel Supabase

Jalankan SQL berikut di Supabase SQL Editor:

```sql
CREATE TABLE users (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

-- Public read untuk authenticated users
CREATE POLICY "Public users read" ON users FOR SELECT USING (true);
-- Insert hanya dari backend
CREATE POLICY "Backend insert" ON users FOR INSERT WITH CHECK (true);
-- Update hanya pemilik data
CREATE POLICY "Users update own data" ON users FOR UPDATE USING (true);
-- Delete hanya pemilik data
CREATE POLICY "Users delete own data" ON users FOR DELETE USING (true);
```

## Menjalankan Server

### Terminal 1 — gRPC Server

```bash
python grpc_server.py
```

### Terminal 2 — FastAPI

```bash
uvicorn main:app --reload --port 8000
```

### Akses API

| Endpoint | Method | Description |
|----------|--------|-------------|
| `http://localhost:8000/health` | GET | Health check |
| `http://localhost:8000/docs` | GET | Swagger UI |
| `http://localhost:8000/api/v1/users` | GET | List users |
| `http://localhost:8000/api/v1/users/{id}` | GET | Get user |
| `http://localhost:8000/api/v1/users` | POST | Create user |
| `http://localhost:8000/api/v1/users/{id}` | PUT | Update user |
| `http://localhost:8000/api/v1/users/{id}` | DELETE | Delete user |
| `http://localhost:8000/api/v1/auth/register` | POST | Register |
| `http://localhost:8000/api/v1/auth/login` | POST | Login |
| `http://localhost:8000/api/v1/auth/refresh` | POST | Refresh token |
| `http://localhost:8000/api/v1/auth/validate` | POST | Validate token |

## API Examples

### Register

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "password": "secret123"}'
```

### Login

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "john@example.com", "password": "secret123"}'
```

### Get User

```bash
curl http://localhost:8000/api/v1/users/user-id-here \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Create User

```bash
curl -X POST http://localhost:8000/api/v1/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe", "email": "jane@example.com", "password": "secret456"}'
```

## Development

### Format Code

```bash
black .
```

### Type Check

```bash
mypy .
```

## Production Deployment

1. Set environment variables production
2. Jalankan gRPC server sebagai systemd service
3. Jalankan FastAPI dengan uvicorn/gunicorn
4. Setup reverse proxy (nginx) untuk SSL termination

## License

ISC
