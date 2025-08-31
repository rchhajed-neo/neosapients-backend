from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
import redis
import uuid
import logging
from fastapi import Request

from app.core.config import settings

logger = logging.getLogger(__name__)
security = HTTPBearer()

# JWT Configuration
ALGORITHM = settings.jwt.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.jwt.ACCESS_TOKEN_EXPIRE_MINUTES


def _load_key_from_path_or_value(value: Optional[str], path: Optional[str]) -> Optional[str]:
    """Return PEM/key value, preferring inlined value; fallback to reading from file path."""
    if value:
        return value
    if path:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as exc:
            logger.error(f"Failed to read key from {path}: {exc}")
            return None
    return None


def _get_signing_and_verification_keys() -> Dict[str, Optional[str]]:
    """Derive signing and verification keys based on configured algorithm."""
    alg = (ALGORITHM or "").upper()
    if alg.startswith("RS"):
        private_key = _load_key_from_path_or_value(settings.jwt.PRIVATE_KEY, settings.jwt.PRIVATE_KEY_PATH)
        public_key = _load_key_from_path_or_value(settings.jwt.PUBLIC_KEY, settings.jwt.PUBLIC_KEY_PATH)
        if not private_key or not public_key:
            raise RuntimeError("RS* algorithm configured but PRIVATE_KEY/PUBLIC_KEY not available")
        return {"sign": private_key, "verify": public_key}
    elif alg.startswith("HS"):
        secret = settings.jwt.SECRET_KEY
        if not secret:
            raise RuntimeError("HS* algorithm configured but SECRET_KEY not set")
        return {"sign": secret, "verify": secret}
    else:
        raise RuntimeError(f"Unsupported JWT algorithm: {ALGORITHM}")

# Redis connection for token blocklist
redis_client = redis.Redis.from_url(settings.redis.URL, decode_responses=True)

def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Create JWT access token with jti for revocation support"""
    to_encode = data.copy()
    now = datetime.now(tz=timezone.utc)
    expire = now + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    
    # Add standard JWT claims
    to_encode.update({
        "iat": int(now.timestamp()),
        "exp": int(expire.timestamp()),
        "iss": "neosapients-api",
        "jti": str(uuid.uuid4()),  # JWT ID for revocation
        "type": "access"
    })
    
    keys = _get_signing_and_verification_keys()
    return jwt.encode(to_encode, keys["sign"], algorithm=ALGORITHM)


def create_refresh_token(data: Dict[str, Any], expires_minutes: int = 60 * 24 * 7) -> str:
    """Create long-lived refresh token."""
    to_encode = {
        "sub": data.get("sub"),
        "username": data.get("username"),
        "scope": data.get("scope"),
        "tenant": data.get("tenant"),
    }
    now = datetime.now(tz=timezone.utc)
    expire = now + timedelta(minutes=expires_minutes)
    to_encode.update({
        "iat": int(now.timestamp()),
        "exp": int(expire.timestamp()),
        "iss": "neosapients-api",
        "jti": str(uuid.uuid4()),
        "type": "refresh"
    })
    keys = _get_signing_and_verification_keys()
    return jwt.encode(to_encode, keys["sign"], algorithm=ALGORITHM)


def decode_token(token: str) -> Dict[str, Any]:
    keys = _get_signing_and_verification_keys()
    return jwt.decode(token, keys["verify"], algorithms=[ALGORITHM])

def is_token_revoked(jti: str) -> bool:
    """Check if token is in blocklist"""
    try:
        return redis_client.exists(f"token_blocklist:{jti}") > 0
    except Exception as e:
        logger.error(f"Error checking token revocation: {e}")
        # In development, allow tokens even if Redis is unavailable to avoid blocking
        try:
            from app.core.config import settings
            return False if getattr(settings.app, "DEBUG", False) else True
        except Exception:
            return True

def revoke_token(jti: str, expires_at: int) -> bool:
    """Add token to blocklist"""
    try:
        # Calculate TTL based on token expiration
        now = int(datetime.now(tz=timezone.utc).timestamp())
        ttl = max(0, expires_at - now)
        
        # Add to Redis with TTL matching token expiration
        redis_client.setex(f"token_blocklist:{jti}", ttl, "revoked")
        logger.info(f"Token {jti} added to blocklist")
        return True
    except Exception as e:
        logger.error(f"Error revoking token: {e}")
        return False

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Get current user from JWT token with revocation check"""
    token = credentials.credentials
    try:
        keys = _get_signing_and_verification_keys()
        payload = jwt.decode(token, keys["verify"], algorithms=[ALGORITHM])
        
        # Check required claims
        if 'sub' not in payload:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        
        # Check token revocation
        jti = payload.get('jti')
        if jti and is_token_revoked(jti):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has been revoked")
        
        return payload
    except JWTError as e:
        logger.error(f"JWT decode error: {e}")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

def require_roles(*required: str):
    """Dependency to check user roles"""
    async def checker(current_user = Depends(get_current_user)):
        roles: List[str] = current_user.get('roles', [])
        if not any(r in roles for r in required):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role")
        return current_user
    return checker


def require_admin_on_write(*admin_roles: str):
    """Dependency that enforces admin roles on write methods, passes on GET/HEAD/OPTIONS."""
    async def checker(request: Request, current_user = Depends(get_current_user)):
        if request.method in ("POST", "PUT", "PATCH", "DELETE"):
            roles: List[str] = current_user.get('roles', [])
            if not any(r in roles for r in admin_roles):
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin role required")
        return current_user
    return checker

async def get_current_active_user(current_user = Depends(get_current_user)):
    """Get current active user"""
    return current_user

async def logout_user(token: str) -> bool:
    """Logout user by revoking their token"""
    try:
        keys = _get_signing_and_verification_keys()
        payload = jwt.decode(token, keys["verify"], algorithms=[ALGORITHM])
        jti = payload.get('jti')
        exp = payload.get('exp')
        
        if jti and exp:
            return revoke_token(jti, exp)
        return False
    except JWTError:
        return False
