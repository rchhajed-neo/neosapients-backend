from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class PaginatedResponse(BaseModel):
    items: List[Dict[str, Any]]
    total: int
    limit: int
    offset: int
    sort: Dict[str, Optional[str]]
    filters: Dict[str, Any]


class TenantUser(BaseModel):
    id: str
    tenant_id: str
    email: str
    username: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    display_name: Optional[str]
    status: str
    user_type: str
    created_at: Optional[str]
    updated_at: Optional[str]


class TenantRole(BaseModel):
    id: str
    tenant_id: str
    role_name: str
    description: Optional[str]
    is_system_role: bool
    is_active: bool
    created_at: Optional[str]
    updated_at: Optional[str]


class TenantPermission(BaseModel):
    id: str
    tenant_id: str
    permission_name: str
    permission_category: Optional[str]
    description: Optional[str]
    is_system_permission: bool
    created_at: Optional[str]
    updated_at: Optional[str]


class TenantUserRole(BaseModel):
    id: str
    user_id: str
    role_id: str
    assigned_at: Optional[str]
    assigned_by: Optional[str]
    expires_at: Optional[str]


