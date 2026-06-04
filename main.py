import sys
import os
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'generated')))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.user_router import router as user_router
from routers.auth_router import router as auth_router
from routers.room_router import router as room_router
from routers.booking_router import router as booking_router
from routers.report_router import router as report_router
from routers.service_router import router as service_router
from routers.profile import router as profile_router
from routers.room_view_router import router as room_view_router

app = FastAPI(

    title="IAETubes API",
    description="gRPC Backend with FastAPI Gateway",
    version="1.0.0"
)

_frontend_url = os.getenv("FRONTEND_URL", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        _frontend_url,
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(room_router)
app.include_router(booking_router)
app.include_router(report_router)
app.include_router(service_router)
app.include_router(profile_router)
app.include_router(room_view_router)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "iaetubes-api"}

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("APP_HOST")
    port = int(os.getenv("APP_PORT"))
    print(f"Starting server on {host}:{port}")
    uvicorn.run(app, host=host, port=port)