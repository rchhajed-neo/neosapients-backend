# NeoSapients Backend Architecture

## 🏗️ System Overview

NeoSapients Backend is a multi-tenant AI agent platform backend service designed to provide platform-level administration with tenant-specific customization capabilities. The system uses a modular architecture with clear separation between platform and tenant concerns, built with FastAPI, PostgreSQL, and Redis.

## 🎯 Architecture Principles

- **Multi-tenancy**: Isolated tenant data with shared platform infrastructure
- **Scalability**: Horizontal scaling for both platform and tenant services
- **Security**: JWT-based authentication with role-based access control (RBAC)
- **API-First**: RESTful APIs with comprehensive documentation
- **Containerization**: Docker-based deployment for consistency and portability

## 🗄️ Database Architecture

### Schema Design

The database uses PostgreSQL with a multi-schema approach:

#### 1. Platform Core Schema (`platform_core`)
Contains platform-level data shared across all tenants:

- User Management:
  - `employees`, `roles`, `permissions`, `employee_roles`, `role_permissions`, `employee_permission_overrides`, `user_registry`
- Agent Management:
  - `agents`, `agent_versions`, `agent_traits`, `agent_templates`, `agent_marketplace`, `agent_pricing`, `tenant_agent_subscriptions`
- Deployments:
  - `environments`, `deployment_pipelines`, `deployment_history`, `environment_resources`, `deployment_approvals`
- Integrations & Traits:
  - `integration_types`, `integration_templates`, `integration_template_versions`
  - `traits`, `trait_versions`, `trait_configuration_templates`, `trait_dependencies`

#### 2. Tenant Schema (`tenant_acmecorp`)
Tenant-specific data (example tenant):

- User Management:
  - `users`, `roles`, `permissions`, `user_roles`, `role_permissions`, `user_permission_overrides`
- Agents & Deployments:
  - `agent_deployments`, `digital_worker_deployments`, `agent_instances`, `agent_configurations`, `environment_configurations`
- Integrations:
  - `tenant_integrations`, `integration_configurations`, `integration_credentials`

### Initialization Flow

Initialization is driven by ordered SQL scripts mounted into the Postgres container:

1. `01-base-schemas.sql` – Create schemas and extensions
2. `02-platform-tables.sql` – Create platform_core base tables
3. `03-tenant-tables.sql` – Create tenant base tables
4. `04-..-12-*.sql` – Feature modules (agents, deployments, integrations, traits, configurations)
5. `13-unique-indexes.sql` – Unique indexes to prevent duplicates
6. `99-seed-users.sql` – Seed data aligned to exact schemas (ensures no table is empty)

All scripts are idempotent; they check existence before creating objects.

### Constraints & Uniqueness

To prevent duplicates, the following unique indexes are enforced:

- Tenant-level:
  - `tenant_acmecorp.roles(tenant_id, role_name)`
  - `tenant_acmecorp.permissions(tenant_id, permission_name)`
  - `tenant_acmecorp.role_permissions(role_id, permission_id)`
  - `tenant_acmecorp.user_roles(user_id, role_id)`
  - `tenant_acmecorp.user_permission_overrides(user_id, permission_id)`
  - `tenant_acmecorp.users(tenant_id, username) WHERE username IS NOT NULL`
  - `tenant_acmecorp.tenant_integrations(tenant_id, instance_name)`

Platform-level tables also include selective unique constraints (e.g., `agents.slug`, template/versions combos) defined in base scripts.

## 🔐 Authentication & Authorization

- JWT tokens with roles/permissions context
- Platform roles and tenant roles mapped via link tables
- RBAC checked in API layer

## 🚀 API Architecture

### API Structure (FastAPI)

```
/api/v1/
├── auth/                          # Authentication
├── platform/                      # Platform routers
│   ├── employees/
│   ├── roles/
│   ├── permissions/
│   ├── tenants/
│   ├── agents/
│   ├── agent_versions/
│   ├── agent_traits/
│   ├── agent_templates/
│   ├── agent_marketplace/
│   ├── environments/
│   └── deployment_pipelines/
├── tenant/                        # Tenant routers
│   ├── tenant_users/
│   ├── tenant_roles/
│   ├── tenant_permissions/
│   ├── tenant_user_roles/
│   ├── tenant_role_permissions/
│   ├── agent_instances/
│   ├── integration_configurations/
│   └── integration_credentials/
├── database/                      # Discovery utilities
└── public/                        # Health, public info
```

Responses are paginated and consistently shaped.

## 🐳 Container Architecture

The `docker-compose.yml` defines:
- `postgres` with mounted `init-scripts/`
- `redis` and `sonarqube` (optional dev services)

## 🔧 Backend Architecture

```
backend/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/        # FastAPI endpoints
│   │   └── api.py            # Router
│   ├── core/                 # Config, auth, logging
│   ├── models/               # SQLAlchemy models (reflect existing tables)
│   └── main.py               # Entry point
└── requirements.txt
```

Config (`app/core/config.py`) composes `DATABASE_URL` from env and loads root `.env`. We do not copy envs between root and backend; follow `env.template` for variables.

## 🧰 Tech Stack and Libraries

### Core Platform
- FastAPI (Python): High-performance, type-hinted web framework with automatic OpenAPI/Swagger docs.
  - Pros (project-specific): Fast development, excellent async support, first-class Pydantic integration for strict schema validation.
- Uvicorn: ASGI server for FastAPI.
  - Pros: Lightweight, production-ready with workers via Gunicorn/uvicorn workers when scaling.
- PostgreSQL: Primary relational database.
  - Pros: Strong JSONB support, robust indexing, schemas for multi-tenancy.
- Redis: In-memory cache/broker (dev service in compose).
  - Pros: Caching, rate-limiting, task queue broker (future Celery usage).
- Docker Compose: Local orchestration of Postgres/Redis/sonarqube and mounting init scripts.

### Data Access & Schema Strategy
- SQLAlchemy 2.0: ORM and Core for DB access. In this project we map to existing tables but do not auto-create them via ORM.
  - Rationale: DDL is owned by SQL files under `init-scripts/` for total control and predictability across environments, while SQLAlchemy provides ergonomic querying and connection management.
  - Pros: Modern 2.0 engine and session patterns, JSON/UUID types, composable queries, easy reflection/mapping to exact schemas.
- psycopg2-binary: PostgreSQL driver.
  - Pros: Stable and widely used; quick to set up for dev.
- Alembic: Included for future migrations, not used for initial creation (handled by SQL scripts).
  - Pros: Safe, versioned migrations when schema evolution is needed post-initialization.

### Validation, Config, and Security
- Pydantic v2: Data validation and serialization of API payloads.
  - Pros: Strict type validation, fast parsing, clean error messages.
- pydantic-settings + python-dotenv: Structured configuration and .env loading.
  - Rationale: Keep application config environment-driven without hardcoding; .env lives at repo root; services do not copy envs between areas; use `env.template` for new environments.
- python-jose[cryptography]: JWT creation/verification.
  - Pros: Standards-compliant JWT handling for auth flows.
- passlib[bcrypt]: Password hashing.
  - Pros: Strong, battle-tested hashing with salt management.

### Async, Integrations, and Testing
- Celery: Task queue (planned/optional) with Redis as broker.
  - Rationale: Offload long-running jobs (e.g., security scans, data sync). Not required to run the API.
- httpx: Async HTTP client for calling external services/integrations.
  - Pros: Async-first, timeouts/retries support.
- pytest + pytest-asyncio: Test framework and async test support.
  - Pros: Familiar tooling, good ecosystem, easy CI integration.

### Why this mix works here
- Strict schema ownership via SQL files guarantees the API always matches the exact DDL (no drift), while SQLAlchemy cleanly maps the same tables for queries and transactions.
- FastAPI + Pydantic keep all request/response contracts explicit and validated.
- Unique indexes (e.g., in `13-unique-indexes.sql`) ensure no duplicate link rows, preventing data integrity issues at the DB layer.
- Redis and Celery give us a path to scale background work without complicating the core API.

## 📊 Data Flow

- Authentication, multi-tenant request handling, and deployment flows remain as previously documented; data now aligns strictly to exact schema columns.

## 🔍 Monitoring & Logging

- Health endpoints and database discovery helpers included (`/database/discover`).

## 🔒 Security

- Passwords hashed with bcrypt in seed; secrets sourced from `.env` (do not commit `.env`).

## 📈 Scaling & Operations

- Connection pooling via SQLAlchemy
- Indexes added for common lookups in schema scripts

---

**Version**: 1.0.0  
**Last Updated**: August 2025  
**Architecture Version**: 1.1
