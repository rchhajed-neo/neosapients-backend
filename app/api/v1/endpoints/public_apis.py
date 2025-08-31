from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session 
from typing import Dict, Any
import uuid as _uuid
import os

from app.core.database import get_db
from app.models.platform_core_models import Tenants

router = APIRouter()


def _to_public_tenant(t: Tenants) -> Dict[str, Any]:
    return {
        "id": str(t.id),
        "tenant_name": getattr(t, "tenant_name", None),
        "tenant_slug": getattr(t, "tenant_slug", None),
        "status": getattr(t, "status", None),
        "subscription_tier": getattr(t, "subscription_tier", None),
        "created_at": getattr(t, "created_at", None),
        "updated_at": getattr(t, "updated_at", None),
    }


@router.get("/tenant/{key}")
def get_tenant_public(key: str, db: Session = Depends(get_db)):
    # Try UUID id
    tenant = None
    try:
        _uuid.UUID(str(key))
        tenant = db.query(Tenants).filter(Tenants.id == key).first()
    except Exception:
        tenant = None

    # Fallback: slug
    if tenant is None and hasattr(Tenants, "tenant_slug"):
        tenant = db.query(Tenants).filter(Tenants.tenant_slug == key).first()

    if tenant is None:
        raise HTTPException(status_code=404, detail="Tenant not found")

    return _to_public_tenant(tenant)


@router.get("/docs/architecture", response_class=HTMLResponse, tags=["public"])
async def get_architecture_docs():
    """
    Get the architecture documentation
    """
    try:
        with open("../ARCHITECTURE.md", "r") as f:
            content = f.read()
        return HTMLResponse(content=f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>NeoSapients Architecture</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
                pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
                code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
                h1, h2, h3 {{ color: #333; }}
            </style>
        </head>
        <body>
            <h1>NeoSapients Architecture Documentation</h1>
            <pre>{content}</pre>
        </body>
        </html>
        """)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Architecture documentation not found</h1><p>The ARCHITECTURE.md file is not available.</p>")


@router.get("/docs/readme", response_class=HTMLResponse, tags=["public"])
async def get_readme_docs():
    """
    Get the project README documentation
    """
    try:
        with open("../README.md", "r") as f:
            content = f.read()
        return HTMLResponse(content=f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>NeoSapients README</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
                pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
                code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
                h1, h2, h3 {{ color: #333; }}
            </style>
        </head>
        <body>
            <h1>NeoSapients Project Documentation</h1>
            <pre>{content}</pre>
        </body>
        </html>
        """)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>README documentation not found</h1><p>The README.md file is not available.</p>")


@router.get("/docs/database", response_class=HTMLResponse, tags=["public"])
async def get_database_docs():
    """
    Get the database schema documentation
    """
    try:
        with open("../init-scripts/README.md", "r") as f:
            content = f.read()
        return HTMLResponse(content=f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>NeoSapients Database Schema</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
                pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
                code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
                h1, h2, h3 {{ color: #333; }}
            </style>
        </head>
        <body>
            <h1>NeoSapients Database Schema Documentation</h1>
            <pre>{content}</pre>
        </body>
        </html>
        """)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Database documentation not found</h1><p>The database schema documentation is not available.</p>")


@router.get("/docs/postman", response_class=HTMLResponse, tags=["public"])
async def get_postman_docs():
    """
    Get the Postman collections documentation
    """
    postman_content = """
# NeoSapients Postman Collections

## Available Collections

### 1. NeoSapients Platform Core Collection
- **File**: `Postman Collection/NeoSapients_Platform_Core.postman_collection.json`
- **Description**: Platform-level APIs for administration and management
- **Endpoints**: Employees, roles, permissions, agents, tenants, marketplace

### 2. NeoSapients Tenant AcmeCorp Collection  
- **File**: `Postman Collection/NeoSapients_Tenant_AcmeCorp.postman_collection.json`
- **Description**: Tenant-specific APIs for AcmeCorp organization
- **Endpoints**: Tenant users, roles, permissions, agent instances

### 3. NeoSapients API Environment
- **File**: `Postman Collection/NeoSapients_API_Environment.postman_environment.json`
- **Description**: Environment variables for API testing
- **Variables**: BASE_URL, TOKEN, PLATFORM_TOKEN, TENANT_TOKEN

## Setup Instructions

1. **Import Collections**: Import both collection files into Postman
2. **Import Environment**: Import the environment file
3. **Configure Variables**: Set BASE_URL to your API server URL
4. **Authenticate**: Use the login endpoint to get authentication tokens
5. **Test APIs**: Use the pre-configured requests to test all endpoints

## Environment Variables

- `BASE_URL`: API server URL (e.g., http://localhost:8000)
- `TOKEN`: JWT authentication token
- `PLATFORM_TOKEN`: Platform-level authentication token
- `TENANT_TOKEN`: Tenant-specific authentication token
- `PLATFORM_ADMIN_EMAIL`: Platform admin email
- `PLATFORM_ADMIN_PASSWORD`: Platform admin password
- `TENANT_SLUG`: Tenant organization slug (e.g., acmecorp)

## Testing Workflow

1. **Platform Admin Login**: Get platform-level access token
2. **Test Platform APIs**: Verify platform management endpoints
3. **Test Tenant APIs**: Verify tenant-specific endpoints
4. **Verify Data**: Check that all endpoints return expected data
"""
    
    return HTMLResponse(content=f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>NeoSapients Postman Collections</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
            pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
            code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
            h1, h2, h3 {{ color: #333; }}
        </style>
    </head>
    <body>
        <h1>NeoSapients Postman Collections Documentation</h1>
        <pre>{postman_content}</pre>
    </body>
    </html>
    """)
