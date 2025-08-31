# Role → API Access Flow

## Login
- POST /api/v1/auth/login (email + password)
- Returns JWT with roles and optional tenant slug

## Platform Roles
- platform_admin
  - Platform Core APIs: tenants, agents, templates, traits, integrations, deployments, environments, pipelines (list/read)
  - Query APIs: /api/v1/platform/{table}/
- platform_ops
  - Ops APIs: environments, pipelines, analytics (read)
- platform_agent_dev
  - Build APIs: agents (list/create/update), templates (list), traits (list)
- platform_agent_ops
  - AI Ops: agents read, quality/analytics read

## Tenant Roles (tenant_acmecorp)
- tenant_admin
  - Tenant APIs: agent_instances, agent_configurations, tenant_integrations, deployments, users manage
  - Query APIs: /api/v1/tenant/{table}/
- tenant_ops
  - Deployments manage, environment_configurations, integration_configurations
- tenant_agent_ops
  - Agents read, analytics read
- tenant_user
  - End user: chat/use agent, agents read

## Public Endpoints
- GET /api/v1/tenant/{id_or_slug} – returns stable tenant shape
- GET /health, GET /docs

Notes
- Enforcement will use dependencies like require_roles/require_permissions (to be wired per endpoint).
- JWT scope = platform or tenant; for multi-tenant users, include allowed_tenants array.
