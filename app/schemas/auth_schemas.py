from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any

class LoginRequest(BaseModel):
    """Login request schema"""
    username: str  # email
    password: str
    tenant: Optional[str] = None  # tenant slug (optional)

class LoginResponse(BaseModel):
    """Login response schema"""
    access_token: str
    token_type: str = "bearer"
    user: Dict[str, Any]

class LogoutRequest(BaseModel):
    """Logout request schema"""
    token: str

class LogoutResponse(BaseModel):
    """Logout response schema"""
    message: str
    success: bool
