from fastapi import APIRouter, Depends
from app.api.v1.endpoints import auth, platform_core_apis, tenant_apis, query_apis, public_apis
from app.api.v1.endpoints.tenant import routes as tenant_routes_pkg
from app.api.v1.endpoints.platform import agents as platform_agents_pkg
from app.api.v1.endpoints.platform import tenants as platform_tenants_pkg
from app.api.v1.endpoints.platform import roles as platform_roles_pkg
from app.api.v1.endpoints.platform import permissions as platform_permissions_pkg
from app.api.v1.endpoints import (
    platform_agent_templates,
    platform_agent_versions,
    platform_agent_traits,
    platform_agent_marketplace,
    platform_environments,
    platform_deployment_pipelines,
    platform_integration_templates,
)
from app.core.auth import get_current_user

api_router = APIRouter()

# Include authentication endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])

# Include comprehensive platform_core APIs (includes all CRUD operations)
api_router.include_router(platform_core_apis.router, tags=["platform_core"], dependencies=[Depends(get_current_user)])

# Include platform routers
api_router.include_router(platform_agents_pkg.router, prefix="/platform", tags=["platform_core","agents"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_tenants_pkg.router, prefix="/platform", tags=["platform_core","tenants"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_roles_pkg.router, prefix="/platform", tags=["platform_core","roles"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_permissions_pkg.router, prefix="/platform", tags=["platform_core","permissions"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_agent_templates.router, prefix="/platform", tags=["platform_core","agent_templates"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_agent_versions.router, prefix="/platform", tags=["platform_core","agent_versions"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_agent_traits.router, prefix="/platform", tags=["platform_core","agent_traits"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_agent_marketplace.router, prefix="/platform", tags=["platform_core","agent_marketplace"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_environments.router, prefix="/platform", tags=["platform_core","environments"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_deployment_pipelines.router, prefix="/platform", tags=["platform_core","deployment_pipelines"], dependencies=[Depends(get_current_user)])
api_router.include_router(platform_integration_templates.router, prefix="/platform", tags=["platform_core","integration_templates"], dependencies=[Depends(get_current_user)])

# Include tenant endpoints under /tenant for consistency
api_router.include_router(tenant_routes_pkg.router, prefix="/tenant", tags=["tenant"], dependencies=[Depends(get_current_user)])

# Generic future-ready query endpoints
api_router.include_router(query_apis.router, tags=["query"])

# Public, simplified endpoints
api_router.include_router(public_apis.router, tags=["public"])
