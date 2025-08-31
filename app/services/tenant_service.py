from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi import HTTPException, status
import logging

logger = logging.getLogger(__name__)

class TenantService:
    """Service for tenant validation and management."""

    # Pre-approved list of valid tenant schemas - load from DB at startup in production
    VALID_TENANT_SCHEMAS: Dict[str, str] = {
        "acmecorp": "tenant_acmecorp",
    }

    @classmethod
    def validate_tenant_slug(cls, tenant_slug: str) -> str:
        """Validate tenant slug and return safe schema name or raise 400."""
        if not tenant_slug:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Tenant slug is required")
        normalized = tenant_slug.strip().lower()
        if normalized not in cls.VALID_TENANT_SCHEMAS:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid or unknown tenant: {normalized}")
        return cls.VALID_TENANT_SCHEMAS[normalized]

    @classmethod
    def get_tenant_user(cls, db: Session, tenant_schema: str, email: str) -> Optional[Dict[str, Any]]:
        """Get tenant user from validated schema.
        Note: schema is validated via mapping; we DO NOT bind it as a parameter.
        """
        try:
            # Build query string with validated schema identifier only
            query_sql = f"""
                SELECT id, email, COALESCE(user_type, 'tenant_user') AS user_type
                FROM {tenant_schema}.users
                WHERE LOWER(email) = LOWER(:email)
                LIMIT 1
            """
            result = db.execute(text(query_sql), {"email": email}).first()
            if result:
                return {"id": str(result[0]), "email": result[1], "user_type": result[2]}
            return None
        except Exception as exc:
            logger.error(f"Error fetching tenant user: {exc}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error accessing tenant data")

    @classmethod
    def load_tenants_from_database(cls, db: Session) -> Dict[str, str]:
        """Optionally load valid tenant schemas from platform_core.tenants on startup."""
        try:
            results = db.execute(text("""
                SELECT slug, schema_name
                FROM platform_core.tenants
                WHERE status = 'active'
            """)).fetchall()
            tenant_map: Dict[str, str] = {row[0]: row[1] for row in results}
            if tenant_map:
                cls.VALID_TENANT_SCHEMAS = tenant_map
                logger.info(f"Loaded {len(tenant_map)} active tenants from database")
            return cls.VALID_TENANT_SCHEMAS
        except Exception as exc:
            logger.error(f"Error loading tenants from database: {exc}")
            # Keep existing mapping on failure
            return cls.VALID_TENANT_SCHEMAS

    @classmethod
    def get_tenant_schema_from_user(cls, current_user: Dict[str, Any]) -> str:
        """Return tenant schema from a JWT-derived user payload."""
        if not current_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
        slug = (current_user.get('tenant') or {}).get('slug')
        if not slug:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing tenant slug in token")
        return cls.validate_tenant_slug(slug)



