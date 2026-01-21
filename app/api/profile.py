from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.core.database import SessionLocal
from app.schemas.profile import ProfileSetupRequest
from app.models.user import User
from app.models.server import Server

router = APIRouter(prefix="/profile", tags=["Profile"])
@router.post("/setup")
def profile_setup(
    payload: ProfileSetupRequest,
    clerk_user_id: str,   # TEMP: passed from frontend header/query
    email: str,           # TEMP: passed from frontend
):
    with SessionLocal() as session:
        # 1️⃣ Get or create user
        user = session.get(User, clerk_user_id)

        if not user:
            user = User(
                id=clerk_user_id,
                email=email,
                username=payload.name,
            )
            session.add(user)
            session.flush()  # make user available for FK

        # 2️⃣ Create server
        server = Server(
            user_id=user.id,
            server_tag=payload.serverTag,
            ip_address=payload.ipAddress,
            hostname=payload.hostname,
            ssh_password_encrypted=payload.serverPassword,  # temp, no encryption yet
        )

        session.add(server)
        session.commit()

        return {
            "status": "ok",
            "message": "Profile setup completed",
            "server_id": str(server.id),
        }
