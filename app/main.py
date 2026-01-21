from fastapi import FastAPI
from sqlalchemy import select
from app.core.database import test_db_connection, SessionLocal
from app.models.user import User
from app.models.server import Server
from app.api.profile import router as profile_router
from fastapi.middleware.cors import CORSMiddleware
from app.api import servers




app = FastAPI(title="AOSS Backend")

app.include_router(servers.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",     # Vite dev server
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(profile_router)
@app.get("/health/db")
def health_db():
    return {"status": "ok", "db": test_db_connection()}


@app.get("/health/orm")
def health_orm():
    with SessionLocal() as session:
        users = session.execute(select(User)).scalars().all()
        servers = session.execute(select(Server)).scalars().all()

        return {
            "status": "ok",
            "user_count": len(users),
            "server_count": len(servers),
        }
