# Database Initialization Scripts

This directory contains SQL scripts for initializing the NeoSapients multi-tenant AI agent platform database.

## Scripts Overview

### `01-base-schemas.sql`
Creates the base schemas:
- `platform_core` - Platform-level tables and data
- `tenant_acmecorp` - Tenant-specific tables for AcmeCorp

### `02-platform-tables.sql` 
Creates all platform_core tables via dynamic SQL execution.

### `03-tenant-tables.sql`
Creates all tenant-specific tables via dynamic SQL execution.

### `04-agents-platform.sql`
Creates agent-related platform tables via dynamic SQL execution.

## Complete Database Schema

### Platform Core Schema (20 tables):
- **employees** - Platform staff accounts
- **roles** - System and custom roles
- **employee_roles** - Links employees to roles
- **permissions** - Access control permissions
- **role_permissions** - Links roles to permissions
- **agents** - Available AI agents
- **agent_versions** - Agent version history
- **agent_templates** - Agent configuration templates
- **agent_traits** - Agent personality traits
- **agent_marketplace** - Marketplace agent listings
- **agent_pricing** - Pricing models
- **tenant_agent_subscriptions** - Tenant subscriptions to agents
- **tenants** - Tenant organizations
- **environments** - Deployment environments
- **environment_resources** - Environment resources
- **deployment_pipelines** - Deployment pipelines
- **deployment_history** - Deployment history
- **deployment_approvals** - Deployment approvals
- **user_registry** - User registry
- **employee_permission_overrides** - Employee permission overrides

### Tenant AcmeCorp Schema (10 tables):
- **users** - Tenant user accounts
- **roles** - Tenant-specific roles
- **user_roles** - Links users to roles
- **permissions** - Tenant-specific permissions
- **role_permissions** - Links tenant roles to permissions
- **agent_instances** - Deployed agent instances
- **agent_customizations** - Agent customizations
- **user_permission_overrides** - User permission overrides
- **agent_deployments** - Agent deployment tracking
- **digital_worker_deployments** - Digital worker deployments

### `99-seed-users.sql` ⭐ **UPDATED**
**Complete seed data for the entire platform including:**

#### **Platform Core Data:**
- **4 Platform Employees** with bcrypt password hashes:
  - `admin@neosapients.ai` (Platform Admin)
  - `agent_developer@neosapients.ai` (Agent Developer) 
  - `ops@neosapients.ai` (Platform Operations)
  - `agent_ops@neosapients.ai` (Agent Operations)

- **8 Platform Roles:**
  - `platform_admin`, `platform_agent_dev`, `platform_ops`, `platform_agent_ops`
  - `tenant_admin`, `tenant_ops`, `tenant_agent_ops`, `tenant_user`

- **4 Employee Role Assignments:**
  - Links employees to their respective roles

- **8 Platform Permissions:**
  - `user.read`, `user.write`, `agent.deploy`, `agent.read`
  - `tenant.manage`, `billing.view`, `billing.manage`, `analytics.view`

- **6 Role Permission Assignments:**
  - Platform admin gets user and tenant management permissions
  - Platform agent dev gets agent-related permissions

- **3 Platform Agents:**
  - Customer Support Agent (chatbot, customer_service)
  - Sales Assistant (assistant, sales) 
  - Data Analyst (analyst, analytics)

- **1 Tenant:**
  - `acmecorp` (AcmeCorp)

- **2 Tenant Agent Subscriptions:**
  - AcmeCorp → Customer Support Agent (Premium: $99.99/month)
  - AcmeCorp → Sales Assistant (Standard: $49.99/month)

#### **Tenant Data:**
- **4 Tenant Users** for AcmeCorp:
  - `admin@acmecorp.com` (Tenant Admin)
  - `ops@acmecorp.com` (Tenant Operations)
  - `agentops@acmecorp.com` (Tenant Agent Operations)
  - `user@acmecorp.com` (Tenant User)

## Usage

These scripts are automatically executed when the PostgreSQL container starts up via Docker Compose. The scripts are idempotent and can be run multiple times safely.

## Expected Data Counts After Initialization

After running all scripts, you should have:

### Platform Core Schema (20 tables):
- **4 platform employees** - Platform staff accounts
- **8 platform roles** - System and custom roles
- **4 employee role assignments** - Links employees to roles
- **8 platform permissions** - Access control permissions
- **6 role permission assignments** - Links roles to permissions
- **3 platform agents** - Available AI agents
- **4 agent versions** - Agent version history
- **3 agent templates** - Agent configuration templates
- **0 agent traits** - Agent personality traits (empty)
- **3 agent marketplace listings** - Marketplace agent listings
- **0 agent pricing** - Pricing models (empty)
- **2 tenant agent subscriptions** - Tenant subscriptions to agents
- **1 tenant** - AcmeCorp organization

### Tenant AcmeCorp Schema (10 tables):
- **4 tenant users** - AcmeCorp user accounts
- **3 tenant roles** - Tenant-specific roles
- **0 user role assignments** - Links users to roles (empty)
- **4 tenant permissions** - Tenant-specific permissions
- **4 role permission assignments** - Links tenant roles to permissions
- **1 agent instance** - Deployed agent instance
- **0 agent customizations** - Agent customizations (empty)
- **0 user permission overrides** - Permission overrides (empty)

**Total: 48+ records across 30 tables**

## Authentication Credentials

### Platform Users:
- **Admin:** `admin@neosapients.ai` / `neosapients@12`
- **Agent Developer:** `agent_developer@neosapients.ai` / `neosapients@12`
- **Ops:** `ops@neosapients.ai` / `neosapients@12`
- **Agent Ops:** `agent_ops@neosapients.ai` / `neosapients@12`

### Tenant Users (AcmeCorp):
- **Admin:** `admin@acmecorp.com` / `neosapients@12` (tenant="acmecorp")
- **Ops:** `ops@acmecorp.com` / `neosapients@12` (tenant="acmecorp")
- **Agent Ops:** `agentops@acmecorp.com` / `neosapients@12` (tenant="acmecorp")
- **User:** `user@acmecorp.com` / `neosapients@12` (tenant="acmecorp")
