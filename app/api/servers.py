from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException
from app.core.database import get_db
from app.models.server import Server

router = APIRouter(prefix="/servers", tags=["Servers"])


@router.get("")
def list_servers(
    clerk_user_id: str = Query(...),
    db: Session = Depends(get_db),
):
    servers = db.execute(
        select(Server)
        .where(Server.user_id == clerk_user_id)
        .order_by(Server.created_at.desc())
    ).scalars().all()

    return [
        {
            "server_tag": s.server_tag,
            "ip_address": str(s.ip_address),
            "hostname": s.hostname,
            "created_at": s.created_at,
        }
        for s in servers
    ]
@router.get("/{server_tag}")
def get_server_by_tag(
    server_tag: str,
    clerk_user_id: str = Query(...),
    db: Session = Depends(get_db),
):
    server = db.execute(
        select(Server).where(
            Server.user_id == clerk_user_id,
            Server.server_tag == server_tag,
        )
    ).scalar_one_or_none()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    return {
        "server_tag": server.server_tag,
        "ip_address": str(server.ip_address),
        "hostname": server.hostname,
        "ssh_username": server.ssh_username,
        "created_at": server.created_at,
    }