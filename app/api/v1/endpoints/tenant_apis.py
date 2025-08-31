from fastapi import APIRouter, Depends, Query, Path, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Dict, Any, Optional
import uuid as _uuid
from pydantic import BaseModel
from app.schemas.tenant_schemas import (
    PaginatedResponse,
    TenantUser,
    TenantRole,
    TenantPermission,
    TenantUserRole,
)

from app.core.database import get_db
from app.core.constants import DEFAULT_LIMIT, MAX_LIMIT, DEFAULT_SORT_DIR
from app.core.auth import get_current_user
from app.services.tenant_service import TenantService
from app.repositories.tenant_repository import TenantRepository

router = APIRouter()


"""Response models moved to app.schemas.tenant_schemas"""


def _list_envelope(items, total, limit, offset, sort_by=None, sort_dir=None, filters=None):
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset,
        "sort": {"by": sort_by, "dir": sort_dir},
        "filters": filters or {},
    }


def fetch_rows(db: Session, schema: str, table_name: str, skip: int, limit: int) -> Dict[str, Any]:
    try:
        total = TenantRepository.count_rows(db, schema, table_name)
        rows = TenantRepository.list_rows(db, schema, table_name, skip, limit)
        return _list_envelope(rows, total, limit, skip)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query failed for {schema}.{table_name}: {e}")


def _column_exists(db: Session, schema: str, table_name: str, column: str) -> bool:
    return TenantRepository.column_exists(db, schema, table_name, column)


def fetch_by_key(db: Session, schema: str, table_name: str, key: str) -> Dict[str, Any]:
    try:
        # Try UUID id
        try:
            _uuid.UUID(str(key))
            found = TenantRepository.fetch_by_id(db, schema, table_name, str(key))
            if found:
                return found
        except Exception:
            pass

        if _column_exists(db, schema, table_name, "slug"):
            found = TenantRepository.fetch_by_slug(db, schema, table_name, key)
            if found:
                return found

        raise HTTPException(status_code=404, detail=f"{table_name} not found")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fetch failed for {TENANT_SCHEMA}.{table_name}: {e}")


@router.get("/agent_instances/", response_model=PaginatedResponse, tags=["Tenant Agent Management"])
def list_agent_instances(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Agent Instances**
    
    Retrieve a paginated list of agent instances deployed within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns agent instances with their configurations and status
    
    **Example:**
    ```bash
    GET /api/v1/agent_instances/?skip=0&limit=25
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "agent_instances", skip, limit)


@router.get("/agent_instances/{item_id}", tags=["Tenant Agent Management"])
def get_agent_instance(
    item_id: str = Path(..., description="Agent instance ID or slug"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant Agent Instance**
    
    Retrieve a specific agent instance by ID or slug.
    
    **Usage:**
    - Provide agent instance ID or slug in the URL path
    - Returns detailed information about the agent instance
    
    **Example:**
    ```bash
    GET /api/v1/agent_instances/123e4567-e89b-12d3-a456-426614174000
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "agent_instances", item_id)


@router.get("/agent_customizations/", response_model=PaginatedResponse, tags=["Tenant Agent Management"])
def list_agent_customizations(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Agent Customizations**
    
    Retrieve a paginated list of agent customizations for the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns customizations applied to agent instances
    
    **Example:**
    ```bash
    GET /api/v1/agent_customizations/?skip=0&limit=25
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "agent_customizations", skip, limit)


@router.get("/agent_customizations/{item_id}", tags=["Tenant Agent Management"])
def get_agent_customization(
    item_id: str = Path(..., description="Agent customization ID or slug"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant Agent Customization**
    
    Retrieve a specific agent customization by ID or slug.
    
    **Usage:**
    - Provide customization ID or slug in the URL path
    - Returns detailed customization configuration
    
    **Example:**
    ```bash
    GET /api/v1/agent_customizations/123e4567-e89b-12d3-a456-426614174000
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "agent_customizations", item_id)


# Tenant User Management
@router.get("/tenant_users/", response_model=PaginatedResponse, tags=["Tenant User Management"])
def list_tenant_users(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Users**
    
    Retrieve a paginated list of users within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns user information including email, name, status, and type
    - Supports filtering by user status and type
    
    **Example:**
    ```bash
    GET /api/v1/tenant_users/?skip=0&limit=25
    ```
    
    **Response includes:**
    - User ID, email, username
    - First name, last name, display name
    - User status (active, inactive, suspended)
    - User type (admin, user, manager)
    - Creation and update timestamps
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "users", skip, limit)


@router.get("/tenant_users/{item_id}", tags=["Tenant User Management"])
def get_tenant_user(
    item_id: str = Path(..., description="User ID or email"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant User**
    
    Retrieve a specific user by ID or email.
    
    **Usage:**
    - Provide user ID or email in the URL path
    - Returns detailed user information including roles and permissions
    
    **Example:**
    ```bash
    GET /api/v1/tenant_users/123e4567-e89b-12d3-a456-426614174000
    GET /api/v1/tenant_users/user@acmecorp.com
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "users", item_id)


# Tenant Role Management
@router.get("/tenant_roles/", response_model=PaginatedResponse, tags=["Tenant Role Management"])
def list_tenant_roles(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Roles**
    
    Retrieve a paginated list of roles within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns role information including name, description, and status
    - Distinguishes between system roles and custom roles
    
    **Example:**
    ```bash
    GET /api/v1/tenant_roles/?skip=0&limit=25
    ```
    
    **Response includes:**
    - Role ID, name, and description
    - System role flag (true for built-in roles)
    - Active status
    - Creation and update timestamps
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "roles", skip, limit)


@router.get("/tenant_roles/{item_id}", tags=["Tenant Role Management"])
def get_tenant_role(
    item_id: str = Path(..., description="Role ID or name"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant Role**
    
    Retrieve a specific role by ID or name.
    
    **Usage:**
    - Provide role ID or name in the URL path
    - Returns detailed role information including assigned permissions
    
    **Example:**
    ```bash
    GET /api/v1/tenant_roles/123e4567-e89b-12d3-a456-426614174000
    GET /api/v1/tenant_roles/admin
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "roles", item_id)


# Tenant User Role Management
@router.get("/tenant_user_roles/", response_model=PaginatedResponse, tags=["Tenant User Role Management"])
def list_tenant_user_roles(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant User Roles**
    
    Retrieve a paginated list of user-role assignments within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns user-role assignments with assignment details
    - Shows which users have which roles
    
    **Example:**
    ```bash
    GET /api/v1/tenant_user_roles/?skip=0&limit=25
    ```
    
    **Response includes:**
    - Assignment ID
    - User ID and Role ID
    - Assignment timestamp
    - Assigned by (who granted the role)
    - Expiration date (if applicable)
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "user_roles", skip, limit)


@router.get("/tenant_user_roles/{item_id}", tags=["Tenant User Role Management"])
def get_tenant_user_role(
    item_id: str = Path(..., description="User role assignment ID"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant User Role**
    
    Retrieve a specific user-role assignment by ID.
    
    **Usage:**
    - Provide assignment ID in the URL path
    - Returns detailed assignment information
    
    **Example:**
    ```bash
    GET /api/v1/tenant_user_roles/123e4567-e89b-12d3-a456-426614174000
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "user_roles", item_id)


# Tenant Permission Management
@router.get("/tenant_permissions/", response_model=PaginatedResponse, tags=["Tenant Permission Management"])
def list_tenant_permissions(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Permissions**
    
    Retrieve a paginated list of permissions within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns permission information including category and description
    - Distinguishes between system permissions and custom permissions
    
    **Example:**
    ```bash
    GET /api/v1/tenant_permissions/?skip=0&limit=25
    ```
    
    **Response includes:**
    - Permission ID, name, and description
    - Permission category (user_management, role_management, etc.)
    - System permission flag
    - Creation and update timestamps
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "permissions", skip, limit)


@router.get("/tenant_permissions/{item_id}", tags=["Tenant Permission Management"])
def get_tenant_permission(
    item_id: str = Path(..., description="Permission ID or name"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant Permission**
    
    Retrieve a specific permission by ID or name.
    
    **Usage:**
    - Provide permission ID or name in the URL path
    - Returns detailed permission information
    
    **Example:**
    ```bash
    GET /api/v1/tenant_permissions/123e4567-e89b-12d3-a456-426614174000
    GET /api/v1/tenant_permissions/read_users
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "permissions", item_id)


# Tenant Role Permission Management
@router.get("/tenant_role_permissions/", response_model=PaginatedResponse, tags=["Tenant Role Permission Management"])
def list_tenant_role_permissions(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant Role Permissions**
    
    Retrieve a paginated list of role-permission assignments within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns role-permission assignments showing which roles have which permissions
    - Essential for understanding role capabilities
    
    **Example:**
    ```bash
    GET /api/v1/tenant_role_permissions/?skip=0&limit=25
    ```
    
    **Response includes:**
    - Assignment ID
    - Role ID and Permission ID
    - Assignment timestamp
    - Assigned by (who granted the permission)
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "role_permissions", skip, limit)


@router.get("/tenant_role_permissions/{item_id}", tags=["Tenant Role Permission Management"])
def get_tenant_role_permission(
    item_id: str = Path(..., description="Role permission assignment ID"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant Role Permission**
    
    Retrieve a specific role-permission assignment by ID.
    
    **Usage:**
    - Provide assignment ID in the URL path
    - Returns detailed assignment information
    
    **Example:**
    ```bash
    GET /api/v1/tenant_role_permissions/123e4567-e89b-12d3-a456-426614174000
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "role_permissions", item_id)


# Tenant User Permission Overrides
@router.get("/tenant_user_permission_overrides/", response_model=PaginatedResponse, tags=["Tenant User Permission Management"])
def list_tenant_user_permission_overrides(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination"),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of records to return"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **List Tenant User Permission Overrides**
    
    Retrieve a paginated list of user permission overrides within the tenant.
    
    **Usage:**
    - Use `skip` and `limit` for pagination
    - Returns permission overrides that grant or deny specific permissions to users
    - Useful for fine-grained access control
    
    **Example:**
    ```bash
    GET /api/v1/tenant_user_permission_overrides/?skip=0&limit=25
    ```
    
    **Response includes:**
    - Override ID
    - User ID and Permission ID
    - Granted flag (true for grant, false for deny)
    - Reason for override
    - Expiration date (if applicable)
    - Creation timestamp
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "user_permission_overrides", skip, limit)


@router.get("/tenant_user_permission_overrides/{item_id}", tags=["Tenant User Permission Management"])
def get_tenant_user_permission_override(
    item_id: str = Path(..., description="User permission override ID"),
    db: Session = Depends(get_db), current_user = Depends(get_current_user)
):
    """
    **Get Tenant User Permission Override**
    
    Retrieve a specific user permission override by ID.
    
    **Usage:**
    - Provide override ID in the URL path
    - Returns detailed override information
    
    **Example:**
    ```bash
    GET /api/v1/tenant_user_permission_overrides/123e4567-e89b-12d3-a456-426614174000
    ```
    """
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "user_permission_overrides", item_id)


@router.get("/agent_configurations/")
def list_agent_configurations(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "agent_configurations", skip, limit)


@router.get("/agent_configurations/{item_id}")
def get_agent_configuration(item_id: str = Path(..., description="Agent configuration ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "agent_configurations", item_id)


@router.get("/tenant_integrations/")
def list_tenant_integrations(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "tenant_integrations", skip, limit)


@router.get("/tenant_integrations/{item_id}")
def get_tenant_integration(item_id: str = Path(..., description="Tenant integration ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "tenant_integrations", item_id)


@router.get("/integration_configurations/")
def list_integration_configurations(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "integration_configurations", skip, limit)


@router.get("/integration_configurations/{item_id}")
def get_integration_configuration(item_id: str = Path(..., description="Integration configuration ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "integration_configurations", item_id)


@router.get("/integration_credentials/")
def list_integration_credentials(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "integration_credentials", skip, limit)


@router.get("/integration_credentials/{item_id}")
def get_integration_credential(item_id: str = Path(..., description="Integration credential ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "integration_credentials", item_id)


@router.get("/agent_deployments/")
def list_agent_deployments(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "agent_deployments", skip, limit)


@router.get("/agent_deployments/{item_id}")
def get_agent_deployment(item_id: str = Path(..., description="Agent deployment ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "agent_deployments", item_id)


@router.get("/digital_worker_deployments/")
def list_digital_worker_deployments(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "digital_worker_deployments", skip, limit)


@router.get("/digital_worker_deployments/{item_id}")
def get_digital_worker_deployment(item_id: str = Path(..., description="Digital worker deployment ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "digital_worker_deployments", item_id)


@router.get("/environment_configurations/")
def list_environment_configurations(skip: int = Query(0, ge=0), limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_rows(db, schema, "environment_configurations", skip, limit)


@router.get("/environment_configurations/{item_id}")
def get_environment_configuration(item_id: str = Path(..., description="Environment configuration ID"), db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    schema = TenantService.get_tenant_schema_from_user(current_user)
    return fetch_by_key(db, schema, "environment_configurations", item_id)
