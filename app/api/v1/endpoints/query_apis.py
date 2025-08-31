from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Dict, Any, List, Optional
import json

from app.core.database import get_db
from app.core.auth import get_current_user
from app.services.tenant_service import TenantService
from app.repositories.tenant_repository import TenantRepository
from app.services.tenant_service import TenantService

router = APIRouter()

# ------------------------------
# Platform (ORM-backed) listing
# ------------------------------

def _platform_model_map() -> Dict[str, Any]:
    from app.models import platform_core_models as models
    mapping: Dict[str, Any] = {}
    for attr_name in dir(models):
        attr = getattr(models, attr_name)
        if hasattr(attr, "__tablename__") and hasattr(attr, "__table_args__"):
            table = getattr(attr, "__tablename__")
            table_args = getattr(attr, "__table_args__") or {}
            schema = table_args.get("schema") if isinstance(table_args, dict) else None
            if schema == "platform_core":
                mapping[table] = attr
    return mapping


def _apply_platform_filters(q, model, filters: Dict[str, Any]):
    for key, value in filters.items():
        if hasattr(model, key):
            q = q.filter(getattr(model, key) == value)
    return q


@router.get("/platform/{table}/")
def platform_table_list(
    table: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(25, ge=1, le=1000),
    sort_by: Optional[str] = Query(None),
    sort_dir: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    filters: Optional[str] = Query(None, description="JSON string of {field:value}"),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    model_map = _platform_model_map()
    if table not in model_map:
        raise HTTPException(status_code=404, detail=f"Unknown platform_core table: {table}")

    model = model_map[table]
    q = db.query(model)

    try:
        filter_obj = json.loads(filters) if filters else {}
        if not isinstance(filter_obj, dict):
            filter_obj = {}
    except Exception:
        filter_obj = {}

    q = _apply_platform_filters(q, model, filter_obj)

    total = q.count()

    if sort_by and hasattr(model, sort_by):
        col = getattr(model, sort_by)
        q = q.order_by(col.desc() if sort_dir == "desc" else col.asc())

    rows = q.offset(skip).limit(limit).all()

    return {
        "items": rows,
        "total": total,
        "limit": limit,
        "offset": skip,
        "sort": {"by": sort_by, "dir": sort_dir},
        "filters": filter_obj,
    }


# ------------------------------
# Tenant (text query) listing
# ------------------------------

TENANT_TABLE_WHITELIST = {
    "agent_instances",
    "agent_customizations",
    "agent_configurations",
    "tenant_integrations",
    "integration_configurations",
    "integration_credentials",
    "agent_deployments",
    "digital_worker_deployments",
    "environment_configurations",
}
# allowed filter keys we will bind safely if present
TENANT_ALLOWED_FILTERS = {"id", "tenant_id", "agent_id", "status"}


def _build_where_and_params(filters: Dict[str, Any]):
    clauses = []
    params: Dict[str, Any] = {}
    for k, v in filters.items():
        if k in TENANT_ALLOWED_FILTERS:
            param_key = f"f_{k}"
            clauses.append(f"{k} = :{param_key}")
            params[param_key] = v
    where_sql = (" WHERE " + " AND ".join(clauses)) if clauses else ""
    return where_sql, params


@router.get("/tenant/{table}/")
def tenant_table_list(
    table: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(25, ge=1, le=1000),
    sort_by: Optional[str] = Query(None),
    sort_dir: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    filters: Optional[str] = Query(None, description="JSON string of {field:value} - allowed: id,tenant_id,agent_id,status"),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if table not in TENANT_TABLE_WHITELIST:
        raise HTTPException(status_code=404, detail=f"Unknown tenant table: {table}")

    try:
        filter_obj = json.loads(filters) if filters else {}
        if not isinstance(filter_obj, dict):
            filter_obj = {}
    except Exception:
        filter_obj = {}

    where_sql, where_params = _build_where_and_params(filter_obj)

    order_sql = ""
    if sort_by:
        # safe-guard: only allow alphanumeric underscore as column name
        if not sort_by.replace("_", "").isalnum():
            raise HTTPException(status_code=400, detail="Invalid sort_by")
        direction = "DESC" if sort_dir == "desc" else "ASC"
        order_sql = f" ORDER BY {sort_by} {direction}"

    # Derive tenant schema from JWT slug mapping
    slug = (current_user or {}).get('tenant', {}).get('slug')
    if not slug:
        raise HTTPException(status_code=400, detail="Missing tenant slug in token")
    tenant_schema = TenantService.validate_tenant_slug(slug)
    total = TenantRepository.count_rows(db, tenant_schema, table, where_sql, where_params)
    items = TenantRepository.list_rows(db, tenant_schema, table, skip, limit, where_sql, order_sql, where_params)

    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": skip,
        "sort": {"by": sort_by, "dir": sort_dir},
        "filters": filter_obj,
    }
