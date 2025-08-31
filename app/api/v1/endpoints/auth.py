from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any, List

from app.core.database import get_db
from app.core.auth import create_access_token, create_refresh_token, decode_token, logout_user, redis_client, is_token_revoked
from fastapi import Request
import time
from app.services.tenant_service import TenantService
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schemas import LoginRequest, LoginResponse, LogoutRequest, LogoutResponse

router = APIRouter()

RATE_LIMIT_MAX = 5
RATE_LIMIT_TTL = 300  # 5 minutes

def _rate_limit_key(ip: str, email: str) -> str:
    return f"login_attempts:{ip}:{email}"

@router.post("/login", response_model=LoginResponse)
async def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)):
    """Login endpoint with secure tenant validation"""
    email = payload.username.strip().lower()

    # Rate limit by IP+email
    try:
        ip = request.client.host if request and request.client else "unknown"
        key = _rate_limit_key(ip, email)
        attempts = redis_client.incr(key)
        if attempts == 1:
            redis_client.expire(key, RATE_LIMIT_TTL)
        elif attempts > RATE_LIMIT_MAX:
            ttl = redis_client.ttl(key)
            raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail=f"Too many attempts. Try again in {max(ttl,0)}s")
    except Exception:
        # On Redis failure, do not block login (best effort)
        pass

    # If a tenant slug is provided, try tenant user login path first
    if payload.tenant:
        try:
            # Validate tenant slug and get safe schema name
            tenant_schema = TenantService.validate_tenant_slug(payload.tenant)
            
            # Get tenant user from validated schema
            tenant_user = TenantService.get_tenant_user(db, tenant_schema, email)
            
            if tenant_user:
                user_claims: Dict[str, Any] = {
                    "sub": tenant_user["id"],
                    "username": tenant_user["email"],
                    "roles": [tenant_user["user_type"]],
                    "scope": "tenant",
                    "tenant": {"slug": payload.tenant},
                }
                token = create_access_token(user_claims)
                # Reset rate limit on success
                try:
                    ip = request.client.host if request and request.client else "unknown"
                    redis_client.delete(_rate_limit_key(ip, email))
                except Exception:
                    pass
                refresh = create_refresh_token(user_claims)
                return LoginResponse(access_token=token, user={**user_claims, "refresh_token": refresh})
                
        except HTTPException:
            # Re-raise HTTP exceptions
            raise
        except Exception as e:
            # Log unexpected errors but don't expose details
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error during tenant login"
            )

    # Platform employee path
    emp = UserRepository.get_platform_employee(db, email)
    if not emp:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    # Verify password using repository
    if not UserRepository.verify_platform_password(db, email, payload.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    # Get roles using repository
    roles = UserRepository.get_platform_roles(db, emp["id"])
    scope = "tenant" if any(r.startswith("tenant_") or r == "tenant_user" for r in roles) else "platform"

    user_claims: Dict[str, Any] = {
        "sub": emp["id"],
        "username": emp["email"],
        "roles": roles,
        "scope": scope,
    }
    if payload.tenant:
        user_claims["tenant"] = {"slug": payload.tenant}

    token = create_access_token(user_claims)
    refresh = create_refresh_token(user_claims)
    # Reset rate limit on success
    try:
        ip = request.client.host if request and request.client else "unknown"
        redis_client.delete(_rate_limit_key(ip, email))
    except Exception:
        pass
    return LoginResponse(access_token=token, user={**user_claims, "refresh_token": refresh})


@router.post("/refresh", response_model=LoginResponse)
async def refresh_token(request: Request):
    payload = await request.json()
    token = payload.get("refresh_token")
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing refresh_token")
    try:
        data = decode_token(token)
        if data.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid token type")
        # Check revocation if needed (reuse revoke mechanism)
        jti = data.get('jti')
        if jti and is_token_revoked(jti):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked")
        claims = {
            "sub": data.get("sub"),
            "username": data.get("username"),
            "roles": data.get("roles", ["tenant_user"]),
            "scope": data.get("scope", "tenant"),
            "tenant": data.get("tenant"),
        }
        new_access = create_access_token(claims)
        return LoginResponse(access_token=new_access, user=claims)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

@router.post("/logout", response_model=LogoutResponse)
async def logout(payload: LogoutRequest):
    """Logout endpoint with token revocation"""
    success = await logout_user(payload.token)
    return LogoutResponse(
        message="Logged out successfully" if success else "Logout failed",
        success=success
    )

@router.post("/register")
async def register():
    """Register endpoint"""
    return {"message": "Register endpoint - coming soon"}


@router.get("/health/redis")
async def redis_health():
    """Health check for Redis and token blocklist metrics."""
    try:
        pong = redis_client.ping()
        # Count blocklisted tokens (may be approximate on large sets)
        count = 0
        for _ in redis_client.scan_iter(match="token_blocklist:*", count=500):
            count += 1
        info = redis_client.info(section="server")
        return {
            "status": "healthy" if pong else "unhealthy",
            "ping": "PONG" if pong else "NO_PONG",
            "blocklist_size": count,
            "redis_version": info.get("redis_version"),
            "uptime_in_seconds": info.get("uptime_in_seconds"),
        }
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Redis error: {exc}")


@router.get("/metrics/revocation")
async def revocation_metrics():
    """Return token revocation metrics (size of blocklist)."""
    try:
        count = 0
        for _ in redis_client.scan_iter(match="token_blocklist:*", count=500):
            count += 1
        return {"blocklist_size": count}
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Redis error: {exc}")
