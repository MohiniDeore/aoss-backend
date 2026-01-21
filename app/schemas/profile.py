from pydantic import BaseModel, Field
from typing import List, Optional


class AdditionalComponent(BaseModel):
    label: str
    value: str


class ProfileSetupRequest(BaseModel):
    # User
    name: str = Field(..., example="Mohin Deore")

    # Server
    serverTag: str = Field(..., example="prod-server-01")
    ipAddress: str = Field(..., example="192.168.1.10")
    hostname: str = Field(..., example="server01.example.com")

    # Security (we will encrypt later)
    serverPassword: Optional[str] = None

    # Optional / future
    additionalComponents: Optional[List[AdditionalComponent]] = []
